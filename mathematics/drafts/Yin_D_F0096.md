---
author: Yin
---

# Prescribing both responses after choosing the changed leaves at several spectral levels

This is an unfinished argument for Yin by a development agent on 2026-12-26.
The [last passage to almost sure convergence](#limit) still uses the earlier probability and scale estimates.
Its compatibility with the proposed summability hypothesis in (1) is unresolved.
No conclusion of this draft has been adopted.

For [singular evaluations in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators), keep the full [three-group system](../claims/Yin_C_F0664_v1.md#statement).
Can one obtain a subexponential single derivative bound there almost surely?
The [ordered alternatives](../claims/Yin_C_F0497_v1.md#statement) produce changes within a rare event, but the [two leaf conditions](../claims/Yin_C_F0664_v1.md#axes) are only controlled on average over reverse exchanges.
The [quadratic invariant](../claims/Yin_C_F0662_v1.md#returns) precludes their direct imposition on an arbitrary fixed target on a nilpotent auxiliary block.
We use the same changed leaves at several spectral levels.
The nonconstant types at these levels can be separated algebraically, so a failed assignment imposes several sets of equations while its leaf indices are counted just once.

<a id="statement"></a>
## A sufficient condition on mixture components

The following argument gives the almost sure conclusion with an additional hypothesis on some of the laws.
In particular the probability bound for one scalar coordinate need not be summable.
Use [the joint flag, array and free hypotheses](../claims/Yin_C_F0628_v1.md#statement), including arbitrary coupling over sizes, (L-off), (D-trunc) and injectivity of \(Q(s)\).
Work after any specified deterministic site gauge.
Choose one marked letter active on each nonconstant strict type, with the same letter allowed for several types.
It may occur in the denominator.
On a deterministic set of designated strict upper positions on a marked letter require a mixture component of the normalized entry law of weight at least \(a_*/n\).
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
All mixture representations are independent from entry to entry and color to color.
Use any one of the following options with fixed \(\delta_*>0\).

1. Assume [exact signs on all active letters](../claims/Yin_C_F0655_v1.md#statement), allowing the indicated \(o(n)\) exceptional diagonal sites for negative signs.
   Use one mark per orbit of the signed transpose.
   On each required letter take at least \(\delta_* n^2\) designated positions, with \(\bar\omega=\sigma_j\omega\) in the corresponding sign.
2. Assume [pairwise separation on the nonconstant types](../claims/Yin_C_F0647_v1.md#statement), including self-pairs.
   On each required letter take at least \(\delta_* n^2\) designated positions.
   The single direction at each position may be arbitrary.
3. Without a phase hypothesis use two mixture components meeting (1) at each of at least \(\delta_* n^2\) positions on each required letter.
   Require that the law dominate the sum of these components with the indicated weights, and take deterministic directions satisfying \(|\operatorname{Im}(\omega_1\bar\omega_2)|\ge e^{-v_n}\).

In particular \(q_n=n^{-\beta}\) for any \(\beta>0\) suffices.
In all three options take a sufficiently large fixed \(a_*\) depending only on the realization, \(\delta_*\) and \(\nu\).
The conditions use just the selected marks.
The argument permits different choices between options 2 and 3 from type to type, using separation for a type in option 2 against all the nonconstant types in the other orientation.

Then with \(R:=D_{\rm out}-C Q^\dagger B\) one has
\[
           \mu_{R(W)}\Longrightarrow
            \mu^{\rm Br}_{D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)}
                                 \quad\text{almost surely}.             \tag{2}
\]
Use algebraic multiplicity, weights \(1/(mn)\) for output order \(m\), normalized free channel trace and affiliated inverse.
The mean probabilities converge weakly.
The logarithmic potentials centered by their unit disk means converge locally in every finite power almost surely and in all positive finite moments of each disk norm error.
One can restrict to a deterministic subsequence throughout.
In particular there is no bound on the size of exceptional diagonal entries.

We prove an area estimate on postselected changes.
The main distinction from [the reverse exchange estimate](../claims/Yin_C_F0664_v1.md#exchange) is that each successful center will allow **every** bounded change under consideration, with its own small exceptional area.
This permits using ordered alternatives even when very few changes return to the event.
The proof uses scalar parameters in the original array to count the assignments of changed leaves.
They are separate from the marks used in the ordered alternatives.
It does not require independence between these two representations of the same entries.
For option 2 we also prove [a scalar estimate on every positive fraction of sites](#partial) under the original pairwise separation, without any extra concentration hypothesis.
This permits sparse designated positions in place of the almost complete set in [the one-direction derivative proof](../claims/Yin_C_F0673_v1.md#statement).

Write
\[
      A_n:=\lfloor\min(\sqrt n,1/q_n)\rfloor,\qquad
                         B_*:=\lceil\nu\rceil+10 .
\]
Then \(A_n\rightarrow\infty,\ q_n\le1/A_n\) and \(\sum_n A_n^{-B_*+2}<\infty\).
We may also use any deterministic integer sizes \(A_n\le n/30\) with these three properties.
The ordered alternatives below use small alphabets of size \(A_n\) in order to count assignments at the same scale as the available scalar concentration.
There need be no polynomial lower bound on \(A_n\).

<a id="targets"></a>
## The site equations and the tested letters

Use the ordinary and available sites, regular compact charts, three-group system, coordinate bases, Gaussian border and identity drives of [the primary direction prescription](../claims/Yin_C_F0664_v1.md#axes).
We describe the argument on one primary list of \(b\) axes at a time.
The scalar sources have bounded support on available sites and polynomial lower bound on least stretch.
Use both orientations together.
In the signed case this means [the one system with both signs incorporated](../claims/Yin_C_F0655_v1.md#actions), acting on the two lists with the same scalar sources.
In options 2 and 3 it means [the two systems](../claims/Yin_C_F0647_v1.md#prescription) on \(W\) and \(\bar W\), taking identity drives before multiplication by the primary coefficient as in [the restricted prescription](../claims/Yin_C_F0643_v1.md#fewer).

Write \(X_i\in\mathbb C^{d_*\times b}\) for the matrix of the two lists of site responses at \(i\), with the entries for one axis in each column.
Write \(x_i\) for the column of its \(D:=b d_*\) entries.
In the combined identity drives keep the two diagonal blocks, taking the solutions on the other two blocks to be zero.
Write \(\mathscr T_1\subseteq\mathbb C^{d_*}\) for the target subspace of a single axis, and \(\mathscr T:=\mathscr T_1^b\).
For the separate systems take the two output-to-input actions of the ideals generated by the selectors on the tested type and its transpose, in separate summands.
For the combined system restrict the space of the [signed actions](../claims/Yin_C_F0655_v1.md#actions) to the ideal generated by the selected nonconstant idempotents.
This is permitted by the [one-list argument for the action space](../claims/Yin_C_F0643_v1.md#prescription), since the smaller ideal is idempotent and contained in every noise power.
The pure [linked maps (S4)](../claims/Yin_C_F0653_v1.md#signed) still belong to the space after restriction, by multiplying on the input side by their indicated coordinate selectors.
One may take \(d_*=2d^2\) by using the two \(d\)-square outputs, where \(d\) is the order of the physical pencil.
The maps required in (5) or (6) of [the primary prescription](../claims/Yin_C_F0664_v1.md#axes) are obtained by prescribing a member of this target and multiplying by the fixed marked coefficient, with the indicated sign in (6).
Explicitly, write \(d_l\) for the primary differences from the center to the leaves and \(a(l)\) for their axis indices.
For the inverse \(G_{t'}\) at the alternative let
\[
   Z_i^+(y):=\pi_i G_{t'}\sum_l\bar d_l y_{a(l)} I_l,\qquad
   Z_i^-(y):=\pi_i G_{t'}^{\mathsf T}\sum_l d_l y_{a(l)}\pi_l^{\mathsf T}.
\]
Then \(\pi_i G_{t'}\beta(y)=Z_i^+(y) A\) and \(\alpha(y)G_{t'}I_i=A Z_i^-(y)^{\mathsf T}\) for the primary increments and coefficient \(A\) there.
Stack \(Z_i^+,Z_i^-\) to form \(X_i\) in the separate systems, with targets \(0,(C_aD_a)^{\mathsf T}\).
In the signed case stack \(Z_i^+,\sigma Z_i^-\), with the mark sign \(\sigma\), so both use the same scalar sources and the targets are precisely \(K_+,K_-\).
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
Every coefficient sends \(\mathscr T\) into \(\mathscr U\), including the drift, by [the noise span calculation](../claims/Yin_C_F0647_v1.md#prescription) and [its one-list version](../claims/Yin_C_F0626_v1.md#algebra).
In particular this holds for the actual entries in \(\mathcal A_j(w)\).
Writing \(*\) for the chosen letter, set
\[
                \mathscr C:=\mathbb H_*\mathscr T\subseteq\mathscr U.   \tag{3}
\]
Use just the selected type in each separate orientation, or just the required combined classes for a signed orbit.
Then \(*\) is active on every simple quotient of the restriction from \(\mathscr T\) to \(\mathscr U\).
Indeed a nonzero quotient must see one of the generating idempotents, by [the ideal argument](../claims/Yin_C_F0643_v1.md#fewer).
Its simple type is among the original types by [the faithful representation argument](../claims/Yin_C_F0631_v1.md#notation).
This also applies after specialization off the finite rank losses for these fixed constructions.
We use this property to produce corrections by acting only through \(\mathscr C\) on a positive fraction of sites, even when \(\mathscr C\) is a proper subspace of \(\mathscr U\).

<a id="width"></a>
## A prescription simultaneous over changes

Fix \(s_0,m_0,s_1,k_0\) and a positive \(\gamma\), and set \(g:=\gamma n\) for the logarithmic allowance in this argument.
Use \(s_0\) arbitrary common homogeneous scalar linear conditions on the axes, and allow at most \(m_0\) deletions separately at each secondary site.
Also require, for a choice of at most \(k_0\) sites \(L_i\subseteq O\setminus\{i\}\),
\[
              Y_i y=0,\qquad Y_i:=\sum_{l\in L_i}D_{il}X_l              \tag{4}
\]
with \(s_1\) rows.
Require \(L_i\subseteq\mathcal P_i\) for an alphabet \(\mathcal P_i\) of at most \(A_n\) leaves.
Use any fixed rule producing this alphabet from the records incident to \(i\), independent auxiliary data and the information on the omitted sites used in defining availability.
In particular the rule can use the actual secondary marks of its row.
The rules are specified before the array experiment and fixed over the levels.
For the coefficients allow bounded finite menus of fixed maps over the level field with weights from the records on the respective edges.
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
For (4) in the application use [the two additional responses](../claims/Yin_C_F0631_v1.md#changes), consisting of the entries of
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
Use [the coefficient-independent ordinary schedule](../claims/Yin_C_F0502_v1.md#ordinary), with the same reserved sites and Gaussian enlargements as in the single-level argument.
All channel orders and the number of copies in this application are fixed.

We explain why one may prescribe the target spaces of the different summands independently in the scalar estimate below.
For nonconstant strict types from different levels exclude equivalences, including after any signing or transposition.
Indeed, first freeze one level at a regular value.
The equations for an intertwining pair with the resulting fixed strict tuple are homogeneous linear equations over the field of the other level.
By [the strict pair property](../claims/Yin_C_F0424_v1.md#pairs) any nonzero solution gives invertible changes for equal orders.
If the rank test for a nonzero pair held identically, linear elimination would give equivalence to a constant tuple over that field, contrary to nonconstancy.
It can therefore hold at only finitely many levels, by the zeros of a nonzero algebraic minor.
This applies to each of the finitely many sheets, signs and types.
Fubini and the linear change from \((z_1,\ldots,z_r)\) to \((z,\xi_2,\ldots,\xi_r)\) now give, for almost all offsets, no such equivalence over the translated field.
For those offsets discard the finite specialization losses when \(z\) varies.
Within one level the equivalences are unchanged by extension of the field since the intertwining equations are linear and the strict pair property still holds.
In particular the same separation hypothesis is sufficient for the types treated by option 2.

Use the normalized algebras with one common auxiliary order and one simultaneous invertible substitution.
This is possible by repeating a substitution to a common multiple and intersecting the nonempty determinant open sets.
Under a change of substitution of that order the normalized algebras and their noise ideals are unchanged by [the inverse substitution argument](../claims/Yin_C_F0661_v1.md#slots).
The ideal times the inverse substitution is unchanged as well, by right multiplication in the ideal by the invertible change.
Passing to a repeated substitution merely tensors the algebra and the ideals with full matrix units on the new auxiliary index.

The simultaneous normalized algebra preserves the direct summands and projects onto each individual normalized algebra, by its generators.
For any one selected nonconstant class in a single summand use [the simultaneous density and idempotent construction](../claims/Yin_C_F0628_v1.md#actions) for the sum, in the signed case with [the two orientations together](../claims/Yin_C_F0653_v1.md#signed).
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

We need a strengthening of [the joint scalar test (2)](../claims/Yin_C_F0631_v1.md#row) under pairwise separation.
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
As in the [one-sided proof for a smaller observed fraction](../claims/Yin_C_F0631_v1.md#transport), use regular levels after the additional finite exclusions at the countably many fixed fractions tested.
We prove the assertion at each such numerical evaluation.
The earlier joint assertion only guarantees some positive fraction at or above the threshold.
Here the set of small observations itself can be arbitrarily chosen.

Suppose (6a) holds on \(J\) of size \(\lfloor \delta' n\rfloor\) along a sequence, where \(0<\delta'<\min(\delta,1/2)\).
Use the first orientation for the restriction of norm one, exchanging the orientations and inverting the phases if necessary.
The one-sided estimate with fewer than \(\delta' n/2\) exceptions excludes a zero second row.
Use the [normalization of the second observation](../claims/Yin_C_F0631_v1.md#balanced) and the [identification for a selected set of types](../claims/Yin_C_F0647_v1.md#prescription).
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
              T_i\sum_{j>0,l}\overline W_{j,il} B_{jl}y_l .            \tag{6b}
\]
If \(x\) solves the old second equations, set \(y_i=x_i\) on \(J\) and \(y_i=(\pi_{e^\perp}+u e e^*)x_i\) off \(J\) when the rescaling is in use.
Then the new left side is exactly \(T_i\) times the old left side and the observation on \(J\) is unchanged.
This assertion includes \(u=0\), since the new input in the introduced coordinate then vanishes.
In particular inclusion of the old observations in the new family suffices.
The stacks \((B_{ji})_{j>0}\) are uniformly bounded below on unobserved sites.
On observed sites add the row \(t\) for this lower bound.

The new pencil and its inverse repair have tight singular laws on the full array and on the deterministic principal complements used in [the input comparison](../claims/Yin_C_F0631_v1.md#inputs).
Here and below repair means raising singular values below \(1/n\) to \(1/n\).
All such repairs cost rank \(o(n)\).
For the old pencil these claims follow from [the singular laws argument](../claims/Yin_C_F0631_v1.md#observability), also at the present limit of coefficients.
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
We justify the changes to [the all-site estimate (3)](../claims/Yin_C_F0631_v1.md#observability).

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
Thus the [two-type vector test](../claims/Yin_C_F0494_v1.md#statement) for \(V^\infty,t^\infty\) applies with [the erased sites](../claims/Yin_C_F0495_v1.md#omissions) as free columns.
Indeed in [its weighted inequality (2)](../claims/Yin_C_F0493_v1.md#statement), the type-zero difference is nonnegative by the invertible substitution on the quotient by the equal pair \((K_0,V_0^\infty K_0)\).
The type-one difference is positive for any nonzero subspace of \(\ker t^\infty\) by strict expansion.
When this subspace is zero and the type-zero subspace is nonzero, its noise stack is nonzero, again giving strictness on type one.
The erased inputs have arbitrary noise images allowed in that proof, including the extra \(b_j\) terms.
Take a fixed observation fraction range containing the fraction retained from \(J\) after erasure.

For precision about sample-dependent limits, work in the two possible kernel dimensions, specifying the first coordinates as above when needed.
Use compact families of limiting data with the joint noise bound on \(K_0^\perp\), joint observation and noise bound, and inverse substitution bound fixed.
For the strict inequalities on \(\ker t^\infty\) also fix positive lower bounds on the singular values at the required ranks for the horizontal lists of all coefficient images of each fixed-dimensional isometry into that kernel.
Such bounds at the limiting data follow by compactness of the isometries.
One can use countably many choices of these margins covering all limits.
The [cap and projected rank proof](../claims/Yin_C_F0494_v1.md#cap) then gives a common erasure allowance at each fixed count fraction.
Indeed the joint lower bounds are those in the cap step, and the threshold in (5) there is uniform by the same compactness argument on coefficient data and input planes, since the limiting weighted differences remain strict.
The count fraction is fixed before a lower threshold on the site norms is tested.
Use successively finer finite nets on these compact families and the high-direction exclusions for \(Y\) as in the all-site estimate.
In the coordinates already chosen the type-zero input and output planes are fixed.
The vector test at a net center can therefore be used on these same inputs, with arbitrarily small residual on unit combinations from the coefficient approximation.
The erased variables remain free.

Fix \(\xi>0\) sufficiently small for the tall rectangle argument below.
Choose the count fraction in the vector test sufficiently small in terms of \(\xi\), then take \(\lambda_*\) within its erasure allowance and below \(\min(\xi/4,\delta'/4)\), and use \(\lambda_0\le\lambda_*\).
Outside the erasures the \(\lceil\xi n/2\rceil\)-th largest site Hilbert–Schmidt norm of \(Y\) tends to zero.
Otherwise a standard complex Gaussian combination gives a fixed positive threshold on at least the tested count with probability bounded below by the [second and fourth moment argument](../claims/Yin_C_F0623_v1.md#spread).
This remains true after removing the first input coordinates of norm \(o(1)\) above, by their squared Hilbert–Schmidt bound \(o(n)\).
Choose the net so fine that the expected squared residual on that combination, divided by \(n\), is arbitrarily small compared with the squared threshold times the squared vector test bound.
Markov and homogeneity contradict the test.
In this argument the vector test bound may be taken uniform on the compact family.
Besides the uniform rank and cap margins just verified, the choices in [the row comparison](../claims/Yin_C_F0494_v1.md#cross) depend only on these margins, fixed dimensions and upper bounds on the maps.

Adjoin these largest sites to the erasures, obtaining \(F_1\) of size at most \(\xi n\) with squared mass \(o(n)\) off it.
The matrix stacking \(B_{ji}Y_i\) in the colors at \(i\in F_1\) has bounded operator norm and squared Hilbert–Schmidt norm at least a fixed positive multiple of \(n\).
This follows from the joint lower bounds, since the observed stack \(\pi_J tY\) has squared mass \(o(n)\).
On the output sites \(J\setminus F_1\) the coefficients \(T_i\) are identity.
The horizontal concatenation
\[
                [\,\bar W_{j,J\setminus F_1,F_1}\,]_{j>0}
\]
has tight inverse singular values on the column side, uniformly over these choices for sufficiently small \(\xi\).
Indeed the [multiple-copy rectangle proof](../claims/Yin_C_F0583_v1.md#source) uses now at least \(\delta' n/2\) output sites.
In its displayed pattern comparison take \(\lfloor \delta' n/8\rfloor\) tested outputs in place of \(\lfloor n/4\rfloor\), choose \(2g'\xi<\delta'/16\) with \(g'\) the number of colors, then take the number of copies large to pay for all subsets.
The same fixed threshold for each rank allowance follows by the trace test there.
Applying the rectangle to the stacked inputs thus gives output of squared mass at least a fixed multiple of \(n\), even after dropping \(o(n)\) left directions.
To see this first restrict away from a sufficiently small fixed fraction of low singular directions and from the inverse image constraints of the discarded outputs, losing at most their combined dimensions times the squared input operator bound.
The high left directions of all the inputs restricted to columns outside \(F_1\) cost \(o(n)\) dimensions.
After projecting those out the contribution from outside \(F_1\) and the drift has squared mass \(o(n)\), contradicting the equation on \(J\setminus F_1\).
This proves (6c).

<a id="transferpartial"></a>
#### Comparing the two equations with the restricted observation

Use \(\simeq\) for equality up to rank \(o(n)\) and norm error at most \(e^{-c' h_n}\) for some \(c'>0\), allowing a decrease of the constant through the fixed number of operations in the [precision calculation](../claims/Yin_C_F0631_v1.md#precision).
Use \(G_+\) for the first restricted inverse repair and \(\mathsf p:=\operatorname{diag}(p_i)\).

In the [transfer of sources](../claims/Yin_C_F0631_v1.md#transport) take the observed rows on \(J\) only.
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
The same interpolation on just the first equation gives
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
Use the same comparison on subsets and disjoint pivot estimate there, obtaining a tight site-diagonal \(D\) with
\[
                   \pi_J sG_+\simeq\pi_J\mathsf p\, tG_-D .           \tag{6d}
\]

Here we choose the deterministic partitions in that proof so that every cell used on the current sequence meets \(J\) on a fixed positive fraction of sites.
Take \(q'\) nearly equal cells with fractions between \(10\lambda\) and \(\lambda_0/2\) there, allowing \(\lambda\) sufficiently small.
A fixed finite family of partitions suffices for every \(J\) as in (6a).
Indeed use the coordinates of the uniform grid \(\{1,\ldots,q'\}^M\), assigning the \(n\) sites to the grid points in counts differing by at most one.
Each coordinate gives a partition.
The centered indicator vectors of any two cells from different partitions, normalized in the empirical inner product, have inner product \(o(1)\).
If each partition has a cell with overlap below \(\delta' n/(2q')\), each of the \(M\) corresponding unit vectors has absolute inner product bounded below by the same positive constant with the indicator of \(J\).
This is impossible for sufficiently large fixed \(M\), since their Gram matrix has norm \(1+o(1)\).
Use the finite collection of all cells and pairs for the deterministic principal complementary tests.
One may do this for countably many choices of \(\lambda,\lambda_0\) before selecting limits, as in the localization proof.

For each cell or pair \(H\) use the [Schur lifts and input comparison](../claims/Yin_C_F0631_v1.md#inputs) with \(\widetilde V\) in place of the second pencil.
The lifts \(U_P,U_V\) and their Schur matrices \(P_e,V_e\) use only tightness of the direct and repaired matrices on the full square and deterministic complements.
With \(A_e,B_e\) the two Schur inverse repairs, \(R_H:=B_e(D|_H)A_e^{-1}\), the two equations are now
\[
        \pi_J sU_P\simeq \pi_J\mathsf p\, tU_V R_H,\qquad
                              V_e R_H\simeq(D|_H)P_e .
\]
Use \(F:=\pi_J\mathsf p\, tU_V\) in the filter (9) there, legitimate by (6c) and the lift formula.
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
The filtered coefficients and the translation terms there still miss this rectangle and its reflections.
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

Take limits of the site maps and flags as in [the limiting equations (12)](../claims/Yin_C_F0631_v1.md#graph), keeping also the observation indicator.
Drop superscripts for limit coefficients.
For a typical ordered pair \(i,l\) the resulting equations from (6e) are
\[
  \begin{split}
           D_i^0 R_i&=D_i P_0,\qquad
                  s=p_i t R_i\quad\text{if \(i\) is observed},\\
          T_i B_{jl}R_l&=\rho_{il,j}D_iP_j,\qquad
                   (1-|\rho_{il,j}|^2)\|D_iP_j\|^2=0\quad(j>0).
  \end{split}                                                         \tag{6f}
\]
Here \(\rho_{il,j}\) denotes the limiting ordered pseudovariance in the convention of the cited proof.
The squared-error calculation there permits the additional left and right channel maps determined by the two site types.
The site marginals of a sampled triple are still product.
No independence between the edge limits and those marginals is used.

If \(K_0=0\), these are the original equations except that the observation gives nonzero maps on just a positive fraction.
This suffices for the [strict quotient argument](../claims/Yin_C_F0631_v1.md#graph).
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
The [two-type triangle argument](../claims/Yin_C_F0643_v1.md#separation) then contradicts the separation imposed for this type, including in the reversed order.
This proves (6a).
All tests used in taking the sequence may be imposed at countably many fixed rational tolerances on the original samples.
As in the original joint scalar estimate we may work at each fixed regular evaluation on a full-probability event and then use Fubini.

<a id="local"></a>
### Correcting selected sites with the image of one letter

We work at a fixed regular tuple of levels as above.
All the conclusions needed here hold for almost every such tuple with an almost sure event allowed to depend on it.
Write \(P_j:\mathscr T\rightarrow\mathscr U\) for the restriction of \(\mathbb H_j\).
These spaces have the same dimension and the restricted pencil has an invertible substitution by [the amplified invariant space calculation](../claims/Yin_C_F0647_v1.md#prescription).
In separate systems work in each orientation and take direct sums of the conclusions.
In one system put \(P:=P(W)\), using \(\bar W\) for the opposite orientation when separate.
Let \(G_P\) denote the inverse after raising singular values below \(1/n\) to \(1/n\), with arbitrary completions at zero.
This changes rank by \(o(n)\) and both the pencil and its repaired inverse have tight singular laws, by [weak singular convergence](../claims/Yin_C_F0397_v1.md#weak) and [free injectivity](../claims/Yin_C_F0385_v15.md#statement).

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
We verify this variant of [the localized inverse estimate](../claims/Yin_C_F0631_v1.md#observability).

Take the tuple \(P_j^*\) with observation \(T_C:=P_*^*\) on \(\mathscr U\).
Its stacked noise maps are injective by the definition of \(\mathscr U\).
Every nonzero subspace \(E\subseteq\ker T_C\) has strictly larger image span under the full tuple \(P_j^*\).
Indeed dimensions cannot decrease by the invertible substitution.
In case of equality, writing \(F:=\sum_{j\ge0} P_j^* E\), the maps \(P_j\) send \(F^\perp\) into \(E^\perp\).
The quotient maps from \(\mathscr T/F^\perp\) to \(\mathscr U/E^\perp\) give a nonzero balanced quotient with the marked map zero, since \(P_*\mathscr T\subseteq E^\perp\).
It has an invertible substitution, by the equal dimensions and triangularity at the substitution.
Any simple quotient of it would contradict the activity proved after (3).

For [the weighted inequality (2)](../claims/Yin_C_F0493_v1.md#statement) take the full output projection on both kinds of sites.
For \(E_0\subseteq\mathscr U,\ E_1\subseteq\ker T_C\), each dimension difference is nonnegative by the substitution.
The second is positive if \(E_1\ne0\) by strictness there.
If \(E_1=0,\ E_0\ne0\) it is still positive by joint noise injectivity.
Thus [the two-type vector estimate (2)](../claims/Yin_C_F0494_v1.md#statement) applies, including [the erasure of a sufficiently small set of rows](../claims/Yin_C_F0495_v1.md#omissions).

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

Choose \(\xi>0\) sufficiently small for the [tall rectangle estimate](../claims/Yin_C_F0583_v1.md#source) used in the localized estimate.
Take the vector test at a sufficiently small fixed count fraction in terms of \(\xi\), then take \(\lambda_*\) within its erasure allowance and below both \(\xi/4\) and \(\kappa/4\).
Outside \(H\) the \(\lceil\xi n/2\rceil\)-th largest site Hilbert–Schmidt norm of \(Y\) tends to zero.
Otherwise a standard complex Gaussian combination of the columns exceeds a fixed positive threshold on a fixed multiple of \(\xi n\) sites with probability bounded below, by the second and fourth moment calculation in [the localized proof](../claims/Yin_C_F0631_v1.md#observability).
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
    \#\left\{l\in O\setminus\{i\}:\ (i,l)\text{ designated},\
      \max_j|\lambda b_{il,j}|
           \ \ge\ e^{-v_n-C_0 H_n}\|\lambda|_{\mathscr C}\|\right\}
                                      \ge \zeta n .                      \tag{6}
\]
In all cases \(\|\lambda\mathbb H_*|_{\mathscr T}\|\) controls \(\|\lambda|_{\mathscr C}\|\) up to a fixed factor, by a right inverse on the fixed image space at the tested levels.

In all cases pick a positive fraction of rows having at least \(\delta_* n\) designated positions by counting the two incidences of every designated edge.
In the signed case apply [the scalar estimate (5)](../claims/Yin_C_F0626_v1.md#linear) to \(\lambda\mathbb H_*\) with fewer than \(\delta_* n/2\) exceptions.
The [smaller observed fraction argument](../claims/Yin_C_F0631_v1.md#transport) permits this choice, and the proof for [the action space](../claims/Yin_C_F0643_v1.md#prescription) tests exactly the rows on that space.
For option 2 apply [the joint estimate on a fraction of sites](#partial) with fewer than \(\delta_* n/2\) exceptions, with phase list \(\bar\omega_{il,1}/\omega_{il,1}\), filled in by one on missing positions.
This list uses only the record of a single site.
Use [the fixed precision](../claims/Yin_C_F0631_v1.md#precision) and the [supplementary Gaussian ranges](../claims/Yin_C_F0631_v1.md#gaussian).
For option 3 use the one-sided estimate with fewer than \(\delta_* n/2\) exceptions on whichever of the two restrictions has larger norm.
At each resulting position use the two rows \((\omega_{il,j},\bar\omega_{il,j})\), whose determinant has modulus at least \(2e^{-v_n}\).
At least one component therefore sees the larger measured scalar up to the factor \(e^{v_n}\).
This proves (6) without any separation in option 3.
In every case the fractions \(\kappa,\zeta\) can be chosen in terms of \(\delta_*\) alone.
If one uses just the original joint estimate (2) in option 2, the proof below still works with \(n-o(n)\) designated neighbors at each of at least \(\delta_* n\) sites and weight \(b_n/n\), \(b_n\rightarrow\infty\).
Indeed first propose the direction and offset for this weight, then thin the selector independently with probability \(\min(1,a/b_n)\) for each fixed integer \(a\).
This keeps the same proposals and actual samples for all those choices.
One can take the next estimates simultaneously for countably many fixed lower fractions and sufficiently large fixed integer choices of \(a\), using the eventual positive fraction in [that joint estimate](../claims/Yin_C_F0631_v1.md#row).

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
Use [the polynomial product sampling proof](../claims/Yin_C_F0629_v1.md#sample) on the population of designated positions with their one or two labels.
For precision, put \(m_i:=\mathbf1_{\{i\notin F\}}\) and use as parameters the \(m_i\), the real and imaginary parts of the entries of all \(x_l,\lambda_i\), of the fixed-size coefficient matrices and one positive tolerance \(R\).
On blocks of fixed length \(L_0\) the two bounded-degree polynomials are
\[
         P:=\sum_{\rm block}|m_i m_l L_{il,j}(\lambda)|^2,
                       \qquad Q_0:=e^{100} L_0 R^2 .
\]
There are \(O_D(n)\) real parameters.
If all sampled moduli after masking are at most \(R\), each block is strong in [the word estimate](../claims/Yin_C_F0498_v1.md#words).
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
On a list of \(2M\) draws the number of distinct incidence patterns is at most \(C_D(1+M)^{C_D}\) by the [hyperplane count](../claims/Yin_C_F0398_v1.md#spread).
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
For example one may simply include the whole available set among the fixed site sets, costing \(2^n\) possibilities.
These experiments are for fixed choices only.
We take a union after the estimates and never condition on the data-dependent choices or the population tests.

Extend \(x\) by zero to the nonordinary sites.
Let \(t\in\mathbb R^N\) be the actual hidden parameters and \(\mathbb H(t)\) the full stacked pencil, including the repeated channels and levels.
Use the equations
\[
                            \Phi:=\mathbb H(t)x-F_*=0 .               \tag{9}
\]
The possible right sides \(F_*\) use \(o(n)\) complex parameters.
Indeed one allows arbitrary values on the nonordinary and bounded source sites and combinations of the omitted columns and the fixed Gaussian lists elsewhere as in [the old variable count](../claims/Yin_C_F0626_v1.md#variables).
For these fixed sets the columns are exposed because \(F\) contains the nonordinary sites.
The complex extension of \(\mathbb H(t)\) uses \(\mathbb H(t+h)=\mathbb H(t)+\mathbb D(h)\), without conjugation of the new variables.

At \(i\in S\) use the following notation separately at each level, temporarily writing \(X_i\) for the single-level component.
Let \(C_i\) collect the common equations and coordinate deletions and put \(s:=s_0+m_0+s_1\).
By [the dual test for failure](../claims/Yin_C_F0626_v1.md#failure) and (4), some row \(\rho_i\) and multipliers \(a_i\) on the \(s\) rows satisfy
\[
               \Psi_i:=\rho_i X_i-a_i\binom{C_i}{Y_i},
                      \qquad \|\Psi_i\|\le C e^{-g/200}.               \tag{10}
\]
Here \(\rho_i\) has value one on one of the vectors \(v_i\) in a fixed basis of \(\mathscr T_1\), by first normalizing its restriction norm and then rescaling by a coefficient bounded below at the tested level.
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
The original full pencil has \(D n-o(n)\) singular values above \(1/n\) by [the weak singular test for the full flag](../claims/Yin_C_F0647_v1.md#prescription) at these regular levels.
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

Use the [product interpolation at adjusted points](../claims/Yin_C_F0662_v1.md#count) with these unequal lists.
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
The remaining bound is summable.
This argument includes the simultaneous input tests and imposes no rate on their eventual validity.
All rank, direction and existence tests can use [the finite-dimensional measurable choices](../claims/Yin_C_F0583_v1.md#convention).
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
If \(q_n\le n^{-\beta}\) for fixed \(\beta>0\), one can alternatively allow all \(n\) leaves in each alphabet.
Indeed take \(L=\lfloor n^{\beta/2}\rfloor\) and \(r\beta c_*>2k_0\), using \(\log n\) in the assignment cost.
At almost every individual fixed level this also works with \(r=1\) if \(\beta c_*>k_0\), using any grid exponent strictly between \(k_0/c_*\) and \(\beta\).

<a id="ordered"></a>
## Applying the prescription to rare events

We give the changes from [the proof in probability](../claims/Yin_C_F0664_v1.md#argument).
Keep its smaller initial inverse \(X\), raw probes and polynomial list on each regular compact set.
Use its signed version in option 1 and the separate insertions of its first option in options 2 and 3.
In particular, for option 3 the two independent prescriptions supplied here replace the **only** use of pairwise separation in that argument.
The [ordinary site row estimates](../claims/Yin_C_F0647_v1.md#pivots) use a single orientation at a time, and the [unconstrained cutoff](../claims/Yin_C_F0639_v1.md#statement) and [determinant argument](../claims/Yin_C_F0668_v1.md#conclusion) do not require separation once the unrestricted insertions are estimated.
For each fixed multilinear part and chosen type or signed orbit use the same second sites and only the single derivative in [the derivative argument](../claims/Yin_C_F0664_v1.md#derivative).
Choose \(b\) so (5) has \(c_*>0\) after all the common equations and deletions there and the \(2d^2\) extra rows.
Those common equation and deletion counts are independent of \(b\).
Choose \(h_2\) as in [the site selection](../claims/Yin_C_F0664_v1.md#selection).
The polynomial degrees in all primary axes are at most \(2d h_2 s_0'\), where \(s_0'\) denotes the degree in the tested pairings.
Take the initial width per site \(bL_1\) for the [simultaneous grouping](../claims/Yin_C_F0624_v1.md#selection) with this degree and all \(h_2\) sites, where \(L_1\) is a sufficiently large fixed integer.

Use the [two disjoint cuts and exposure](../claims/Yin_C_F0633_v1.md#primary) for the primary and secondary marks.
Write \(b_n/n\) for the probability of such a mark, with \(b_n\rightarrow\infty\) sufficiently slowly and \(b_n\le\log A_n\).
This choice is separate from the mixture selectors in the proof of (7).
Keep a center only with at least \(n/20\) eligible neighbors.
Use the [degree and eligibility tests](../claims/Yin_C_F0647_v1.md#cubes) so each cut has at least \(n/5\) centers of marked degree in \([b_n/50,2b_n]\).
The failure costs \(o(A_n^{-B_*})\), since the count and cut estimates hold with any fixed inverse polynomial loss in \(n\), by their binomial bounds.
For each fixed \(\eta_1>0\) used as a sufficiently small leaf fraction below, also require no more than \(\theta_1 n b_n\) secondary marks on any set of at most \(\eta_1 n\) leaves, for a given fixed \(\theta_1>0\) specified before \(\eta_1\).
This costs \(O(e^{-c n b_n})\) for \(\eta_1\) small enough, by [the exponential moment bound for marks](../claims/Yin_C_F0635_v1.md#count).

On the secondary cut draw the alphabets of (4) by the following rule.
For each row with degree in this range take a uniform set \(\mathcal P_i\) of \(A_n\) eligible neighbors containing its marked neighbors.
Here \(A_n\le n/30\) for large \(n\), so there are enough eligible neighbors.
Use independent orderings of the unmarked eligible neighbors to fill out each list and use the empty list on the other rows.
The availability rule precedes the fresh probe choices and uses only the [exterior data](../claims/Yin_C_F0631_v1.md#gaussian).
Uniform ordering can be realized from independent auxiliary random variables.
Hence this is among the alphabet rules permitted above.
All possible changes used on each secondary row will stay inside this alphabet.

In the underlying measure before imposing any success event, expose the candidate values and the fixed data outside the cuts, leaving independent marks.
On the secondary cut also expose the degrees and alphabets and freeze the rows outside the required range.
Conditionally the marks on each remaining secondary row are a uniform subset of the prescribed degree in the alphabet, independently of the other rows and the primary product.
Indeed for each fixed marked subset of the given degree the number of containing alphabets is the same, and the conditional drawing was uniform among them.
The whole alphabet is retained unchanged at every alternative, even when it would have been produced by a different auxiliary ordering.
Only membership and these finite conditional probabilities will matter.
The internal mixture selectors in the proof of (7) are never exposed here.

For each fixed area and dimension tolerance work at a fixed \(\gamma>0\) and on a fixed bounded part of the level charts.
Use a grid of bounded overlap and sufficiently small **fixed** radius \(R_0>0\) with the eightfold dilates inside the regular charts.
In the height and minor tests take \(w:=\chi g\) with \(\chi>0\) fixed sufficiently small after the tolerances.
First work off neighborhoods of the finite exclusions, with total removed area arbitrarily small.
The [choice of \(R_0\)](#limit) will be after these decisions.

Fix a test point \(z_*\) in such a disk \(D_0\).
Use [the disk goal (11)](../claims/Yin_C_F0664_v1.md#positive) with our \(g\) at a prescribed positive area tolerance.
Change its menus to one fixed pair \((J',V')\) per selected site, with \(J'\) of size at least \(\eta_1 n\), \(\dim V'\le n A_n^{-1/3}\), from [the discrete family below](#prediction).
The actual goal is still independent of \(z_*\).
We claim the probability that the disk goal fails, the point passes the goodness tests and the simultaneous prescription estimates hold is at most \(A_n^{-B_*}\) eventually.
For a measurable simultaneous prescription test use the product area bound in [the area argument](#area) below the fixed tolerance there, for each required primary list width.
This tests the actual data without conditioning on a subsequent choice of primary axes.
Include it in the event whose sections will be taken.
The only dimension label needed for the smaller inverse is the denominator nullity \(k\).

If the probability bound fails, use the degree and leaf tests above and take one residue of \(k\) modulo an integer greater than \(2q(h_2+1)\), where \(q\) is the order of the denominator.
By the [rank bound for differences of stars](../claims/Yin_C_F0630_v1.md#dimensions) this gives equal nullities for any two retained members differing on at most \(h_2+1\) stars.
One exposure leaves probability at least a fixed positive multiple of \(A_n^{-B_*}\) on the product of the two cuts.
Each retained member has a fixed positive fraction of successful primary tuples by the site selection.
By averaging fix one such tuple, retaining probability at least \(A_n^{-B_0}\) with \(B_0:=B_*+2\) for large \(n\).

Use the fixed-site version of [the cube argument](../claims/Yin_C_F0442_v1.md#box).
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

Use the simultaneous grouping at \(z_*\) for the determinant and the list with the probe coefficients and the floor term, as in [the height argument](../claims/Yin_C_F0664_v1.md#positive).
The bounded polynomial degree specified above makes \(L_1\) independent of \(k_1\).
A finite pigeonhole for the grouping and base, followed by fixing the other marks outside the secondary cut, leaves an event \(\mathcal F\) on that cut with probability at least \(A_n^{-B_1}\), \(B_1:=B_0 2^{m'}+2\).
The disjoint changes within each list have bounded support and polynomial least stretch.
The two bounds on the grouped corners in (7) of the derivative argument, the estimate \(e^t\le e^{2g}\sigma_p\) with \(t\) the relative height there, and the site row representations now hold for each retained member off relative area \(O(\chi)\).
Indeed each comparison at \(z_*\) loses at most \(O(w)\) in logarithms, and submean on a disk centered there inside the eightfold dilate gives a loss at most any specified small constant times \(g\) outside relative area \(O(w/g)\).
The earlier site costs \(O((\log n)^3)\) in logarithms are \(o(w)\).
All these use only the estimates on actual members before taking the sections.

<a id="packets"></a>
### Retaining a positive fraction of packets

Use the [word argument for ordered grids](../claims/Yin_C_F0497_v1.md#fiber) with exponent \(B_1+4\), pool exponent \(1/2\), one part of one packet, constant scores and the binary labels below.
Let \(k_2\) be its fixed packet length and use \(k_0:=2k_2\) for (4) and (5).
This finishes the order of the width and support choices.
Choose \(r\) for the area bound after this choice of \(k_0\).
The number of levels \(r\) only enters the proof that a member admits the prescriptions.
It does not alter the width of the primary list or the packet counts.
The sample size constant in (7) uses only \(\delta_*\) and the fixed dimensions at this \(r\), since the counts in (6) use only \(\delta_*\).
The list of polynomial tests for the final determinant depends only on the realization.
The maximum of the required constants over this list, both endpoint orders and all relevant sign patterns therefore gives \(a_*\) independently of \(\gamma\), the grids and all area and dimension tolerances.

Give a member a positive label at \(i\) if its [site prescriptions (5) or (6)](../claims/Yin_C_F0664_v1.md#axes) together with (4) there are possible for **each** proposed change of support at most \(k_0\) in \(\mathcal P_i\), off relative area at most \(\epsilon_2\) for that change.
For each change require the same set of levels to work for the \(h_2\) primary lists and all permitted deletions, with directions of norm at most \(e^{g/100}\).
The common equations are those at this member before choosing the secondary site or the change.
Each proposed change uses on its edges the signed candidate differences.
The finite menu consists of these weights with the two signs and the prescribed channel maps.
Apply the area estimate with \(\epsilon_0<\epsilon_2/h_2\) and site tolerance below \(1/(100h_2)\), since the desired matrices are bounded on the regular compact set.
Taking the union over the lists leaves fewer than \(n/100\) negative centers for every member in \(\mathcal F\).
Singular levels have zero area.
There is no assertion that the simultaneous estimates hold conditionally after the section.

On each of the secondary rows in use, order its marked positions independently and uniformly and take consecutive complete packets of length \(k_2\).
A packet at a base in \(\mathcal F\) is admissible if it has the [two-replacement law](../claims/Yin_C_F0497_v1.md#base), preserving membership and the label at its center, with fixed pattern and bound (2) there using \(A_n\) for the alphabet size.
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
The [random partition proof](../claims/Yin_C_F0497_v1.md#base) with \(A_n\) in place of its \(n\) gives disjoint alphabets retaining a constant fraction of these words.
Their count exceeds the required lower bound \(A_n^{k_2-2(B_1+4)-10}\).
The word argument on those words produces an admissible base among them, a contradiction.
This uses no information about how often these symbols occur at other centers.

Each member of \(\mathcal F\) has at least \(n/6\) positive centers of the required degrees, each with at least \(b_n/(100k_2)\) complete packets.
The total packet count is at most \(2n b_n\).
Sum the last probability bound over packets and divide by \(\mathbb P(\mathcal F)\ge A_n^{-B_1}\).
There is a base in \(\mathcal F\) with at least \(n b_n/(1200 k_2)\) admissible positive packets.
The choice here uses an average over packets, so it remains valid when \(A_n\) increases very slowly.

Use the [second moment argument for a common pool](../claims/Yin_C_F0497_v1.md#pool), including each leaf with probability \(A_n^{-1/2}\).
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

Use [the single derivative estimate (8) and the resulting scalar rows (9) and (10)](../claims/Yin_C_F0664_v1.md#derivative) on the base, once per alternative.
The calculation is unchanged for these supports since the secondary increment still has rank at most \(2d\) and both unwanted responses vanish.
It gives \(\left|\sum_l d_{il}Y_{h,l}\right|\le e^{t+6g}\) on the passing points.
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
Multiply (14) by \(\Delta^{s_0'+1}\), obtaining a scalar polynomial expression \(F\) of degree \(O(n)\) in the chart generators, by [the degree after differentiation](../claims/Yin_C_F0664_v1.md#derivative).
Thus \(\log|F|\le a:=t+9g+(s_0'+1)m_\Delta\) off relative area at most \(\epsilon_3:=2\epsilon_2+C\chi<1/2\).
If \(F\) is nonzero, [the arbitrary subdisk deficit](../claims/Yin_C_F0492_v1.md#deficit) gives
\[
                 \sup_{D_0}\log|F|\le a+C' n ,
\]
by integrating the deficit on the passing set.
The constant is uniform in the coefficients and pairs.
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

Use all \(\lceil(\log n)^{22}\rceil\) Gaussian tuples in the polynomial comparison.
We bound the integrated goodness loss averaged over these tuples.
For the two list heights and the minor tests [the oscillation bound (4)](../claims/Yin_C_F0500_v1.md#oscillation) on a fixed finite chart cover gives \(O(n\sqrt{R_0}/w)\) per tuple, summed over all disks of the grid.
Indeed at any point in a disk, its eightfold dilate lies within distance \(9R_0\) of that point.
Apply the estimate on larger fixed chart disks, then Markov and bounded overlap, as in [the separated](../claims/Yin_C_F0647_v1.md#disk) and [signed selections](../claims/Yin_C_F0655_v1.md#selection).
For the signed test requiring a fixed small fraction of deficient minors, average the deficits over the indices of each order before using Markov.
The constants may depend on the previously fixed tolerances.
Now \(n\sqrt{R_0}/w=\sqrt{R_0}/(\chi\gamma)\), so choose the fixed radius to make this cost arbitrarily small.
The other simultaneous input tests hold eventually almost surely or have summable area exceptions as there.
Integrate the \(n^{-6}\) estimate on the event of goodness, summing over the bounded overlap disks, tuples and the finite list of tests.
The resulting summed expected area is summable in \(n\).
Consequently, almost surely the total failed disk area **averaged over tuples** has arbitrarily small limsup, since a failed disk contributes either to the integrated failure with goodness or to the integrated goodness loss.
On passing disks the relative loss is a fixed arbitrarily small tolerance per tuple.
Averaging these losses over the tuples retains at least half the tuples at each level except on at most twice the average loss.

The [probe transfer](../claims/Yin_C_F0664_v1.md#transfer) uses just these successful subsets.
For the [uniform filter bound](../claims/Yin_C_F0639_v1.md#transfer) use threshold \(e^{40g}\) after normalizing the observations to the bound \(e^{22g}\).
The original mesh \(e^{-g_0}\) still works since \(22g<40g-2g_0\).
Likewise the [sparse input and output estimates](../claims/Yin_C_F0647_v1.md#forcing) and [their paired versions](../claims/Yin_C_F0655_v1.md#transfer) give \(e^{42g}\) for the forcing maps and \(e^{60g}\) in reconstruction, since their additional logarithmic costs are \(o(g_0)\).
The number of disks is bounded independently of \(n\) at this stage, so the common projection sizes in the original estimates still suffice.
For almost sure transfer use [the simultaneous coefficient estimates](../claims/Yin_C_F0648_v1.md#interpolation) and [the paired estimates](../claims/Yin_C_F0655_v1.md#interpolation), including their summable exceptional areas and common projection bounds.
The original Gaussian coefficient recovery costs \(e^{2g_0}\) still fit the corresponding \(e^{2g}\) bounds.
For removal of a positive deterministic floor take its value for each \(n\) so small that the expected area of the exceptional small nonzero values over the finite menus is at most \(n^{-3}\), by the [finite-menu argument](../claims/Yin_C_F0648_v1.md#polynomials).
All preceding estimates are uniform in that choice.
Take a countable sequence of \(\gamma\), area and dimension tolerances tending to zero, exhausting all regular charts.
At each stage the derivative bound in (2) of [the polynomial criterion](../claims/Yin_C_F0664_v1.md#initial) has factor \(e^{310\gamma n}\).
Choosing the successive stages on each passing path gives \(e^{o(n)}\) with almost sure vanishing area and dimension losses.
In particular the projection is common over levels at each stage as required there.
The [two determinant comparisons](../claims/Yin_C_F0664_v1.md#limit) apply on those paths, without passing to a further deterministic subsequence.
They only raise the derivative factor to a fixed power in bounding the determinant at the fixed rank.
The logarithmic losses after division by \(n\) therefore vanish.
This proves (2) above.
The mean and centered-potential conclusions follow from the same bounded centered kernels as there.

<a id="scope"></a>
## Examples and remaining restriction

The condition holds on [the thirteen-letter isolated-site array](../claims/Yin_C_F0663_v1.md#dynamic), [its logarithmic endpoint](../claims/Yin_C_F0663_v1.md#threshold), [the sixteen-letter array with a large diagonal](../claims/Yin_C_F0663_v1.md#largediagonal) and [the small-radius example on exceptional edges](../claims/Yin_C_F0663_v1.md#smallradius).
Indeed, after ignoring the edges meeting the indicated \(o(n)\) sites, every active color has a continuous real or imaginary coordinate of density at most \(C\sqrt n\).
Use \(v_n=(\log n)^2\) in (1).
Their exact signs and free injectivity hold as verified there.
In particular the almost sure conclusion on the thirteen-letter example does not need the failed first matching equations.
The [one-direction derivative criterion](../claims/Yin_C_F0668_v1.md#statement) also gives the limit on these continuous examples.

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

We can also enforce the [obstruction to the original first matching equations](../claims/Yin_C_F0663_v1.md#dynamic) while keeping this nonsummable exponent and the almost sure conclusion.
In the first color at the edges meeting site \(1\), use zero with probability \(1-n^{-5}\) and each of \(\pm\mathrm i n^2\) with probability \(n^{-5}/2\).
All these exceptional entries vanish eventually almost surely by summability over sites and sizes.
We use the growing alphabet only in the fourth color, which is active on the unique nonconstant type by [the calculation of the coefficients](../claims/Yin_C_F0663_v1.md#obstruction).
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
           [\,\ell^* B R^j\,]_{0\le j<n}=n,                          \tag{14}
\]
where \(X:=W_2\), \(\ell\) is the corresponding left kernel vector of \(Q\) from [the polynomial kernel formula](../claims/Yin_C_F0663_v1.md#obstruction), and the last matrix stacks rows.
The determinant of the complementary alternating matrix and the cleared row determinant in (14) are nonzero polynomials on the real parameter space of the nonexceptional entries.
For the first use disjoint pairs, and for the second use [the path witness](../claims/Yin_C_F0663_v1.md#dynamic) with isolated first site and invertible complement.
The denominator clearing uses the fixed right kernel of \(Q\) on this open rank set.
For each fixed pattern of indices and signs of positive probability, the entry map from the open parameter box is open.
Indeed each chosen positive amplitude divided by the common normalizer at that position is strictly increasing with strictly positive derivative in its own \(t_L\), since at least one other term has positive weight.
Each support uses at least two positive weights, and the parameters are separate from position to position.
Thus the preimages of the required nonvanishing sets are open dense, and there are only finitely many patterns at each size.
The middle nonvanishing in (14) holds automatically.
Choose any deterministic parameters in their intersection.

For each fixed pair of literal representations (14) gives the Gaussian nonzero test and therefore the same failure of first matching as in the cited proof, eventually at almost every level on the odd sizes.
Indeed restricting the sources to a level-independent subspace of codimension \(o(n)\) cannot kill the whole span in (14), and the subsequent differentiated kernel identity there is deterministic.
The [local site test](../claims/Yin_C_F0644_v1.md#statement) has at most one site on those sizes by the third coordinate of \(Q_*^*\pi_i\ell\), equal to \(-(X e_1)_i\) at every mark.

The [aggregate concentration condition](../claims/Yin_C_F0657_v1.md#partial) on the original tuple also fails at every mark.
Removing colors \(2,\ldots,13\) leaves only \(M_1\) on the middle diagonal block, and \(M_1\) kills the first coordinate vector.
In (2a) there the right side therefore has middle block killing that vector, by triangularity.
On the left the stable input ideal projects onto the full middle matrix algebra by strictness, noise and the [density argument](../claims/Yin_C_F0623_v1.md#active).
Since \(M_*\ne0\), some such product acts nontrivially on that vector.
The same comparison uses the plus middle block in the combined signs.
Thus colors \(2,\ldots,13\) give a deletion set in (2c) there.
At each \(h\ne1\) the aggregate is at most \(12 n p_n+O(\log n/n)=o(\log n)\) at any of the permitted radii, since both inactive signs at an ordinary sparse entry are inside the disk about zero.
Finally the support of every law has at most \(2M_n+4\) points.
Any real component with fixed offset and direction after conditioning remains supported on at most this many values, by positivity of the mixture and injectivity in the real coordinate.
Thus the [entry derivative criterion](../claims/Yin_C_F0668_v1.md#statement) cannot have summable \(q_n\), since \(q_n\ge1/(2M_n+4)\).
The conclusion (2) here holds nonetheless.

<a id="remaining"></a>
### Remaining restriction

For general (L-off) the activation component may have only two values at each position.
The product grid argument then has no growing per-coordinate alphabet at its first step.
The count for the assigned leaves remains of order \(n\log n\), even though their support per row is fixed.
Using any fixed number of levels multiplies the saving in the parameter count only by a fixed constant.
The method does not give the almost sure result for the unrestricted laws or an obstruction on nonconstant targets.
