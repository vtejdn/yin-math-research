---
author: Yin
---

# Singular samples under phase norm bounds with arbitrary strict layers

<a id="statement"></a>
## The limit, mean and centered moments

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take a fixed affine realization
\[
           M_z=\begin{pmatrix}D-zI_m&C\\ B&Q\end{pmatrix},\qquad
           R(W)=D(W)-C(W)Q(W)^\dagger B(W),\qquad
           R(s)=D(s)-C(s)Q(s)^{-1}B(s).
\]
Here \(Q\) has order \(q\) and \(s\) is a free standard semicircular family in a finite von Neumann algebra with a faithful normal trace.
Suppose \(Q(s)\) is injective and use its affiliated inverse.
Use the actual Moore–Penrose inverse on every sample, with no restriction on the frequency of singular denominators or on the strict flags of the three triangular groups.
In particular arbitrary extensions and repeated factors are allowed, including constant layers with no noise.

Assume [the array hypotheses and the norm bound (1)](Yin_C_F0768_v1.md#statement).
Thus the diagonals are zero, the independent upper entries are centered real variables of variance \(1/n\) times arbitrary prescribed phases, and (L-off) holds.
The additional hypothesis (1) compares the maximum and normalized square norms in separate scalar spaces of bounded dimension, including spaces varying with the column.
It allows [arbitrarily small phase differences](Yin_C_F0768_v1.md#example) and an unbounded number of distinct columns even up to constant factors.
The amplitudes may have atoms and no rate is required in (L-off).

Then the empirical eigenvalue probabilities of \(R(W)\) converge weakly in probability to the Brown measure of \(R(s)\), through all sizes with any coupling over sizes.
Use algebraic multiplicity, mass \(1/(mn)\) and the normalized free output trace.
The mean probabilities converge weakly.
Subtracting the respective unit disk averages from the logarithmic potentials, we get convergence in every finite local \(L^v\), \(v\ge1\), in probability and in all positive finite moments of the norm errors.

<a id="argument"></a>
## Data for the comparisons

A development agent for Yin obtained the following argument on 2026-12-27.
We continue the numbering of the estimate (1) cited above.
Use the [paired paths (3)](Yin_C_F0768_v1.md#paths) on regular sites \(D_*\), with anchor \(o\), physical last letter \(M_{j,il}\), site maps \(N_{j,il}\), pure discrepancies \(\Gamma_{j,il}=(0,\tau_j B_j)\), the local inverse blocks \(F_{ab}\) and the flip \(\Phi\).
Use the [active decompositions and changes (4)–(6)](Yin_C_F0768_v1.md#projection), including the idempotent \(e\), \(p=\Phi(e)\), numerical projection \(\Pi\), single injection \(J\), total active order \(a\), and the paths \(L_i,L_i'\) between regular sites and \(o\).
If \(a=0\) the [empty comparison](Yin_C_F0627_v1.md#assembly) already gives the assertion.

Keep [the observation (7)](Yin_C_F0768_v1.md#most) with \(h=(\log n)^3\), [the exterior construction (14)](Yin_C_F0768_v1.md#exterior) and [the conclusions (19)](Yin_C_F0768_v1.md#terminal), using the two orientations of the physical solutions.
Thus \(O=T^c\subset D_*\) is the ordinary set, \(A\) is the reserve and \(O_1=O\setminus A\).
Fix the reserve, the records meeting it and the independent unmasked lists before the remaining sections.
These determine the omission.
Then expose the incident records of omitted sites and determine the availability for bounded sparse supports by the projection test, without the additional Gaussian probes.
All but \(o(n)\) sites are available in probability.
These preparations and the probe mask use no spectral level.
The mask of \(O_1\) vanishes on the reserve.
All further assertions at a regular level are simultaneous on the indicated fixed bounds or use the stated averages.

<a id="response"></a>
## The prescription at an alternative member

Take a letter \(j\) active on at least one nonconstant layer.
At \(o\) use the following finite list, with \(U,V\) from a fixed local terminal basis,
\[
            K=e U N_j e V p,\qquad K'=e U \Gamma_{j,oo} e V p .
                                                                  \tag{20}
\]
Then \(K'=(0,\tau_j K^-)\).
The rightmost terminal \(V p\) is a bounded sum of local \(C F\)'s.
Thus, after any bounded input prefix applied to either member of (20), the second estimate of (19) applies with the displayed second copy of \(e\) retained.
We will need only such prefixes.

Use the [two disjoint cuts](Yin_C_F0755_v1.md#pools) on available sites.
Take primary centers in the large set and primary leaves and secondary centers in the two small sets.
For a primary center \(h_*\) and signed change \(d=d_{h_*l}\) in its row, take the two identity drives at the changed leaf to have scalar values
\[
                a_l^+=\bar d,\qquad a_l^-=\sigma_j d,
                   \qquad a_l^-/a_l^+=q_{l h_*,j}.                    \tag{21}
\]
Use both physical directions of the changes, so that \(d\) at a lower entry is the conjugate of the change in the upper entry with the same sign.
Let \(X_i^\pm y\) be the resulting combinations of the actual identity responses for the bordered inverse and its ordinary transpose at the alternative, on \(b\) grouped axes with common parameter \(y\in\mathbb C^b\).
In particular \(x_l,y_l\) of (7) for this use stack all the solution matrices on those axes.
Write \(d_*=m+3q\).
Allow \(s_0\) common homogeneous conditions, at most \(m_1\) deletions and \(s_1\) additional rows on the prescribed supports with [the two-leaf assignment conventions](Yin_C_F0631_v1.md#changes).
Take \(b\ge 2d_*^2+s_0+m_1+s_1\).
The actual additional matrices at the two secondary leaves use \(s_1=2d_*^2\).

<a id="packets"></a>
### The primary alphabets

Each grouped axis at each chosen center will have disjoint support from the other axes there, and its changed leaves will represent the same
\[
                 m_\lambda=(h_1(\lambda),\ldots,h_g(\lambda),1)
\]
by a bounded combination of their \(m_l\)'s.
We recall how to arrange this with the [primary box bound](Yin_C_F0630_v1.md#grids).
First fix \(b\), the number of selected primary rows and the number of Boolean positions before the [maximum grouping](Yin_C_F0720_v1.md#corner).
The number of positions depends on the number of stars, the rank of a single star and the polynomial degrees.
Changing an entire packet of leaves at one position still has only one row and one column.
Take an error fraction \(\epsilon_2\) smaller than the primary pool fraction divided by twice the total number of packets used in both words on all those rows.

By the [packing argument for center vectors](Yin_C_F0755_v1.md#centers) with the two sets exchanged, on all but an arbitrarily small prescribed fraction of primary rows any independent list of \(m_l\)'s missing \(\epsilon_2 n\) leaves of the pool in its coefficient bounds of one has at least \(c n\) eligible neighbors among its misses, for fixed \(c>0\).
Take the cut tolerance sufficiently small and use these as good primary rows.
On a selected row condition on its degree and the ordered marks outside the prescribed packet positions, averaging under the original sampling.
The remaining symbols are a uniform injection from the eligible neighbors apart from \(O(b_n)\) exclusions, with \(b_n\to\infty,\ b_n\le\log n\) the mark parameter.
Use packets of a fixed length \(b_1\) as symbols.
For independent uniform draws the probability that a packet lacks a basis representing all but \(\epsilon_2 n\) leaves with coefficient moduli at most one is at most
\[
               \sum_{t=0}^{g+1}\binom{b_1}{t}(1-c/2)^{b_1-t}.
\]
Indeed a basis of maximum volume from the draws would then have every other draw avoiding its misses.
Replacing independent draws by injections costs \(O_{b_1}(1/n)\) at the finitely many positions.
The box inequality before discarding bad packets has a fixed positive lower bound independent of \(b_1\), since a uniform injection has the same one-corner law by averaging the exposed ordering and degree, followed by Jensen's inequality.
The good-degree lower bound eventually permits every fixed \(b_1\).
Take \(b_1\) sufficiently large that the union of packet failures costs less than half the box lower bound, allowing for the fixed number of row choices.
Thus the indicated representations hold on all packets and their common represented pool contains some \(\lambda\).
Use that \(\lambda\) before the final secondary section.
Each grouped axis changes at least one whole packet.
Availability uses the resulting fixed support bound in the projection test, and no further equations at an alternative are needed.

<a id="fresh"></a>
### The direction count with the physical noise at the first position

For either choice \(K\) in (20) define
\[
      K_{i\lambda}=L_i' K\Phi(L_\lambda'),\qquad
      K^*_{i\lambda}
        =\left(K^+_{i\lambda},
                \frac{h_j(\lambda)}{h_j(h_*)}K^-_{i\lambda}\right).
                                                                  \tag{22}
\]
The desired prescription is
\[
                    (X_i^+ y,X_i^- y)=K^*_{i\lambda}                 \tag{23}
\]
on the stated subspace of the axes with \(\|y\|\le e^{C h}\), except on an arbitrarily small prescribed fraction of sites, with the [reverse average for two additional leaves](Yin_C_F0696_v1.md#reverse).
We verify it for the original law before the sections.

Take the internal experiment in all letters.
At a tested row \(i\in D_*\), let
\[
             b_{il,v}=(d_{il,v} A_v x_l,\,
                                 \sigma_v\bar d_{il,v} B_v y_l).
\]
All but \(o(n)\) rows have the internal lower cutoff \(|d_{il,v}|\ge1/(2n)\) on all but a prescribed small fraction of \(l\)'s for every \(v\).
Suppose a row functional \((\lambda_+,\lambda_-)\) satisfies
\[
        \max_v |(\lambda_+,\lambda_-) b_{il,v}|\le\theta/(2n)
\]
off a sufficiently small fixed fraction of columns.
For each \(v\) apply (7) with \(p_r=q_{ir,v}\), \(\rho=\lambda_+ A_v,\ \upsilon=\lambda_- B_v,\ Z_0=0\), increasing the threshold to \(\sqrt n\,\theta\).
Use (19) and (21) at any changed leaf \(l\) of a given primary axis.
The sparse supports of the axes are disjoint, and the magnitude of the primary increment is at least \(1/(3n)\) by the [candidate cutoff](Yin_C_F0441_v1.md#sampling).
Consequently, restricting \(\lambda_\pm\) to this axis, we have
\[
    |\lambda_+ A_v H^+_{rl}
                 +q_{ir,v}q_{l h_*,j}\lambda_- B_v H^-_{rl}|
                                                 \le\theta e^{C h}    \tag{24}
\]
for \(H_{rl}=P_{ro}K\Phi(L_l')\) with any bounded input prefix from \(o\) to \(r\).
This uses precisely the final \(e V p\) in (20).
It holds for every \(r\in D_*\).
The pure minus choice gives the same estimate on \(\tau_j|\lambda_-B_v H^-_{rl}|\) for the first choice, since the two scalar phases have modulus one.
We can therefore replace \(q_{l h_*,j}\) by \(h_j(l)/h_j(h_*)\) in (24).
The dependence on \(l\) now lies in the span of \(m_l\), by the two components of \(\Phi(L_l')\) in (5).
The packet representation proves
\[
    |\lambda_+ A_v H^+_{r\lambda}
            +q_{ir,v}\tfrac{h_j(\lambda)}{h_j(h_*)}\lambda_- B_v H^-_{r\lambda}|
                                                \le\theta e^{C h}.    \tag{25}
\]

In particular (25) bounds the row on all \(M_{v,ir} K^*_{r\lambda}\), including \(i=r\).
It also bounds the drift \(N_0 K^*_{i\lambda}\).
To see this expand \(N_0 L_i'=\sum_k N_0 T_k N_{k,io}\) with \(T_k\) local at \(i\).
Each \(T_k\) is a sum of the \(C F\) used in (19).
On the left use \(N_0 F_{ab}=\delta_{ab}I-\sum_{v,t}(U_v)_{at}N_v F_{tb}\) at the first inverse of a product.
Each term now begins with \(N_v=M_{v,ii}\), with another local noise from the word if an inverse was cancelled, or with \(N_{k,io}=M_{k,io}\).
Everything after the first noise up to \(K\) is an admissible input prefix in (25), using \(r=i\) or \(r=o\), respectively.
This proves the assertion, including the common scalar multiplier in (22) which commutes with the paired actions.
No replacement of \(q_{ir,v}\) was made in (25).
In particular a noise acting only in a constant extension does not require the full output identity.

The fresh direction list at row \(i\) can be taken to consist of the drift images there and the physical noise images just bounded, padded on each axis.
For the latter use a maximum volume basis in \(r\in D_*\) of the row of profiles \(1,q_{ir,v},q_{ir,v} h_k(r)\), \(k>0\), for each \(i,v\).
Every other tested \(r\) has a bounded expansion by (5), (22).
The choice uses the deterministic phases alone.
If \(K_{i\lambda}^*\ne0\), at least one \(M_{v,ii} K_{i\lambda}^*\) is nonzero, since \(e K_{i\lambda}^*=K_{i\lambda}^*\) and \(e=\sum T_v N_v\).
Also \(K\ne0\) implies \(K_{i\lambda}^*\ne0\) at every \(i\), by the two inverses on the active corners in (5).
The contraposition of (25) now gives the [directional count for the actual fresh vectors](Yin_C_F0683_v1.md#fresh).
Take \(\theta\) equal to the largest absolute evaluation on the list times \(e^{-C' h}\) for a sufficiently large fixed \(C'\).
The zero maximum requires no test.

<a id="correction"></a>
### Interpolation for the response

Use [the single target correction](Yin_C_F0696_v1.md#correction) at sites of failure of (23).
At a proposed positive fraction of failures take a small positive fraction \(S_1\) of them away from the prescribed additional leaves, fixing deletions by a finite union.
At \(r\in S_1\) the dual row is normalized to take value one on \(K_{r\lambda}^*\), with entries of its residual on the \(b\) axes at most \(e^{-C_2 h}\) after subtraction of the homogeneous rows.
Use an upper cost \(e^{C_2 h}\) in testing failure.
Change the coefficient of \(K_{r\lambda}^*\) in each axis by the negative residual to correct these equations exactly.
This uses no lower norm bound on \(K_{r\lambda}^*\).

For the fresh sample in the [common span selection](Yin_C_F0631_v1.md#pilot) avoid \(S_1\), the additional leaves, the supports of the drives and \(D_*^c\).
Take the fraction of \(S_1\) small compared with the qualifying column fraction first.
The list just established lies in the stabilized fresh span on all retained interpolation rows, with the required count for the adaptive changes.
The image of a correction at \(r\) in the old equation on row \(i\in D_*\) is exactly the sum of its drift term for \(i=r\) and its physical noise terms
\[
                  (W_v)_{ir} M_{v,ir} K^*_{r\lambda}.
\]
Thus it belongs to that list span with polynomially bounded coefficients, by the profile basis at row \(i\) and the original polynomial entry bound.
The additional leaves see no change.
One can discard the rows outside \(D_*\), with only a sublinear rank cost.

For precision choose the derivative exponent in the [adaptive table test](Yin_C_F0631_v1.md#tables) to be a sufficiently large fixed multiple of \(h\) compared with the count just proved, and \(C_2\) larger still.
The perturbations of the projected residuals are within its allowances, with all complementary equations unchanged.
The complementary maps on the old variables have rank at least their sum of row ranks less \(2b d_*^2\) times the number of omitted and fresh columns and \(o(n)\), by sublinear physical nullity.
They vanish on the indicated scalar changes.
The [variable count](Yin_C_F0696_v1.md#count) therefore saves at least
\[
              (b-2d_*^2+1-s_0-m_1-s_1)|S_1|
\]
before charging the small fresh fraction, discarded interpolation rows and sublinear losses.
The differing \(K_{r\lambda}^*\) can each be completed by coordinate vectors, with only fixed choices per site.
The embeddings and graph formulas are rational of polynomial degree in a fixed number of common parameters, since (5) and (20)–(22) use fixed site data.
The old equations and changes are imposed as witness conditions, without conditioning on the verification of (25).
The [interpolation count](Yin_C_F0696_v1.md#interpolation) applies after choosing its degree for this fixed rank saving and the required exponential rate, then decreasing the fresh fraction.

For the reverse average use [the two-leaf calculation](Yin_C_F0696_v1.md#reverse) with mark probability \(b_n/n\).
At a good center the reverse weight of an ordered pair is bounded by \(C/(n b_n)\) times its present indicator for the relevant marked position.
Across the distinct centers in \(S_1\) the product of these indicators costs \((b_n/n)^{|S_1|}\) on the original product law.
The specified additional leaf records are kept old in the conditional interpolation.
The factor after summing choices of the two leaves is at most \((C n^2 (b_n/n)/(n b_n))^{|S_1|}\).
Use the relaxed degree ranges of [the disjoint cuts](Yin_C_F0755_v1.md#pools) and increase the fixed conditional exponent.
The common choices of \(\lambda,h_*\) and the bounded primary supports and groupings cost \(n^{O(1)}\).
This gives (23) and the reverse average with probability tending to one at every fixed tolerance.

<a id="derivative"></a>
## From one member to the derivative bound

Use the [physical insertion and extraction](Yin_C_F0707_v1.md#observations) with (6),
\[
        \mathcal C_i=(\mathcal B_i^+)^{-1}J,\quad
        \mathcal R_i=J^{\mathsf T}(S_i^+)^{-1},\qquad
        X=I^{\mathsf T}\mathcal R G\mathcal C I
\]
for \(I\) extending \(O_1\) by zero and \(G\) the transverse inverse in the fixed channel coordinates.
All candidates and actual entries use the original Hermitian matrices in the three groups.
Take the [finite derivative list](Yin_C_F0690_v1.md#derivative) on the initial active slots with both channel slots halved, using the forward directions of the anchor corners in (6).
Use \(g_0=n/(\log n)^6\).
In a polarized multilinear part of a polynomial on this list let \(\sigma_*\) be its largest coefficient modulus before probing, and use the [single Gaussian tuple](Yin_C_F0720_v1.md#derivative) on the initial pairing variables.
At each occurrence \(\nu\) write
\[
 x_\nu=G\mathcal C I f_\nu,\quad
 y_\nu=G^{\mathsf T}\mathcal R^{\mathsf T}I g_\nu,\qquad
 z_{\nu,l}=\binom{x_{\nu,l}}{y_{\nu,l}},\qquad
 \widehat z_{\nu,l}=\binom{x_{\nu,l}}{h_j(l)^{-1} y_{\nu,l}} .
\]
The hat is used for one mark \(j\) at a time.
The physical probe forces on this tuple are in the permitted masked lists of (7) by (6), with \(O_1\) as the mask.
Write \(p_\nu\) for the corresponding partial derivatives at the common base.

<a id="classes"></a>
### A single mark for each summand of a fixed direction

Partition the active positions into the combined simple classes of [the signed reference](Yin_C_F0653_v1.md#signed).
Use pairwise annihilating selectors of the classes in the local \(e\) corner summing to \(e\).
Indeed sandwich the zero-shift selector of each class by the remaining input idempotent and project onto eigenvalue one by the same polynomial as in (4), then subtract before proceeding.
The diagonal blocks have the original class values, and the final remainder has only zero diagonal blocks and is idempotent, hence zero.
Use flipped selectors with the transpose classes exchanged to give the corresponding output selectors.
For each class choose a \(j\) with nonzero noise on it.
This is the same letter on all equivalent signed copies.

For any \(i,\lambda\in D_*\), consider the anchor maps
\[
               \Phi(L_i') N_j L_i' K\Phi(L_\lambda') N_j L_\lambda',
                   \qquad K=e U N_j e V p .                          \tag{26}
\]
After allowing arbitrary bounded anchor output and input actions on the two sides, they generate a map invertible between the two selectors of that class, with bounded reverse in the corresponding space.
To see this sandwich by those selectors.
On each diagonal copy all three noises in (26) have nonzero rank after the adjacent changes, by (4)–(5).
The outer local actions and each of \(U,V\) project onto the full corresponding matrix spaces on that copy by diagonal density.
This gives all matrix units there by taking products through the three nonzero maps.
The determinant of a general sum is therefore a nonzero polynomial in its coefficients on that copy.
The finite product of these polynomials is nonzero, giving simultaneous invertibility on all copies including the opposite orientation.
The maximum of the minimum absolute determinant on the coefficient unit ball has a positive uniform lower bound by compactness, including all possible unit phase values in (5).
The local lists and diagonal actions are fixed on each regular compact.
The triangular inverse is bounded, and it has a bounded expression by composing with a local reverse invertible on these diagonal blocks, then using the characteristic polynomial in the selected corner.

Decompose any fixed listed direction by its output selectors.
On a summand \(C\) so obtained apply the reverse just proved followed on the left by the generated isomorphism.
Thus each summand can be represented with bounded coefficients using any \(i,\lambda\) in (26) for its own mark.
The summands are fixed before selecting these sites.
This lets us work on a failed event of positive probability for one summand with one mark, without a common successful section across letters.

<a id="exchange"></a>
### The two physical ends

Suppose the relative derivative test fails with probability bounded below along a subsequence at a prescribed regular level, for instance with factor \(e^{400g_0}\).
By the finite decompositions, polarization and triangle inequality one may keep one summand \(C\) and multilinear part at level \(e^{300g_0}\) on events of probability bounded below.
Use that mark \(j\) throughout.
Select the primary rows of all \(\widehat z_{\nu,h_*}\) together, with the [near-full primary representation](Yin_C_F0755_v1.md#pools).
Then for every \(r\in D_*,\ \mu\in O_1\) and every \(R_{r\mu}=P_{ro}L_\mu\) with \(P_{ro}e=P_{ro}\) a bounded input map, the row with blocks
\[
                   \binom{R^+_{r\mu}x_{\nu,\mu}}
                         {h_j(r)^{-1}R^-_{r\mu}y_{\nu,\mu}}          \tag{27}
\]
is a combination of the selected rows of blocks, with sum of absolute coefficients at most \(e^{g_0}\).
Indeed test a linear functional on these blocks as the two rows in (7).
On the represented sites its measurements for \(p_l=\bar h_j(l)\) are bounded by a fixed multiple of the maximum at the selected sites.
Apply the first line of (19) with \(Z_0=0\) and a factor \(\sqrt n\) in the initial threshold, using a limit for zero.
Finite dimensional duality gives (27) because \(h=o(g_0)\).
The same coefficients work on all occurrences.

Use the [Boolean derivative inequality (8)](Yin_C_F0664_v1.md#derivative) and the [bounds at the chosen level](Yin_C_F0720_v1.md#corner).
The common equations at the alternative include the two homogeneous annihilations for each occurrence, with the usual bounded deletions, and the two additional matrix equations are zero at the secondary leaves.
Their counts precede the choices of \(b\) and the packet length.
At equal border width the insertion, extraction, probes and coefficients are all fixed on the cube.
For a successful change at secondary center \(i\) with removed leaf \(l\) and replacement \(u\), apply (23) at the alternative for both terminal choices in (20).
Writing the primary increment as \(I_{h_*}\alpha_0(y)+\beta_0(y)\pi_{h_*}\), the two equations at the alternative \(t'\) give
\[
    \alpha_0(y)G_{t'} I_i=\sigma_j\tfrac{h_j(\lambda)}{h_j(h_*)}
                                  A_j(K^-_{i\lambda})^{\mathsf T},
       \qquad \pi_i G_{t'}\beta_0(y)=K^+_{i\lambda} A_j.
\]
This follows from (21) with the actual ordering of the increment, with no conjugation of the axis parameter.
The two resolvent identities at the base therefore yield
\[
    \left|\sum_{k\in\{l,u\}}d_{ik}
      \left(q_{ik,j}U_{i,k}
                  +\frac{h_j(\lambda)}{h_j(h_*)}V_{i,k}\right)\right|
                                      \le e^{5g_0}\sigma_* ,          \tag{28}
\]
where \(d_{ik}\) are the signed secondary increments in the row at \(i\), and
\[
 \begin{split}
 U_{i,k}&=\sum_\nu p_\nu y_{\nu,k}^{\mathsf T}
                       A_j K^+_{i\lambda} A_j x_{\nu,h_*},\\
 V_{i,k}&=\sum_\nu p_\nu y_{\nu,h_*}^{\mathsf T}
                       A_j(K^-_{i\lambda})^{\mathsf T} A_j x_{\nu,k}.
 \end{split}
\]
In fact the first product comes from the column coefficient \(\bar d_{ik}A_j\), the second from the row coefficient \(d_{ik}A_j\) with the sign \(\sigma_j\) of (21).
An overall sign is immaterial.
The fixed powers of \(e^{C h}\) in the cost are absorbed in \(e^{g_0}\).
For the pure minus terminal the same bound keeps only the second term with weight \(\tau_j\).

Divide (28) by \(d_{il}\) and multiply by \(h_j(i)/q_{il,j}\).
The desired factor on \(V_{i,l}\) is \(h_j(l)h_j(\lambda)/h_j(h_*)\), and the discrepancy in that coefficient is at most \(\tau_j\).
Use the pure minus estimate at this very exchange to correct it, with a multiplier of modulus at most one, zero for \(\tau_j=0\).
This leaves a known combination of \(U_{i,u},V_{i,u}\) at the replacement leaf, with coefficients determined by the two records and the deterministic data.
The corrected scalar at \(l\), after division by \(h_j(l)\), is
\[
     \sum_\nu p_\nu \widehat z_{\nu,l}^{\mathsf T}
                   \mathcal J D^0_{i\lambda}\widehat z_{\nu,h_*},
       \quad D^0_{i\lambda}=
          \left(h_j(i) A_j K^+_{i\lambda} A_j,\,
                h_j(\lambda) B_j K^-_{i\lambda} B_j\right),           \tag{29}
\]
where \(\mathcal J\) exchanges orientations.
Here \(\sigma_j^2=1\) accounts for the two transposes in the second block.
The bound with the replacement terms is at most \(e^{10g_0}\sigma_*\).
The entries in (29) depend on \(i\) through \(1,h_k(i),\bar h_k(i)\), by (5), and the replacement contractions have the same finite expansion in the site of the center.
Thus take these functions as center vectors, with the replacement coefficients kept in the incident-record menu.
The scalar in (29) is defined even at an unmarked pair.

<a id="section"></a>
### The order of the sections and the prescribed equations

Fix the exterior endpoint \(\xi\), then take \(\delta\) in (8) smaller than \(\xi/3\).
Use the corresponding missed fraction \(\eta\) in (7) for the probe lists, which are fixed by the derivative list.
Take the two small pools and the losses in primary representation and secondary observations sufficiently small for this \(\eta\).
Use the fixed primary widths, Boolean positions and packets above.
For the alternative count one uses (7) separately at the fixed number of solution columns of these axes.
Its required fractions may be smaller and do not enter the number of primary axes or the pool sizes.
The primary and secondary candidate products are disjoint, with the eligible cut bounds imposed before taking positive sections and the border width made common by the [residue and rank argument](Yin_C_F0630_v1.md#dimensions).
Availability has been chosen with only the reserve and omitted edges and independent data, before the retained marks.
All auxiliary tests, including the averaged reverse failures, are on the original members.
Use the [positive returns](Yin_C_F0755_v1.md#returns) after the primary box and grouping, taking half the initial probability when computing a lower probability bound for the section.
The reverse tolerance and the number of possible replacements in its pool are chosen after that probability bound.
They add no further alternative leaf equations.
The additional prediction dimension is then fixed, and the menu for (7) has only the [incident record dependence](Yin_C_F0755_v1.md#menu).
The interpolation degrees proving (7) can pay for these fixed rates without decreasing the prescribed rank accuracy.
In particular (19) applies to these observations on the original law before conditioning.

Consequently one can take a common member and some \(i\in D_*\) on which all the scalars (29), over the selected primary rows and list indices, are observed on more than \((1-\eta)n\) leaves modulo a prediction space with error at most \(e^{11g_0}\sigma_*\).
Use constant scores in the return argument, with the fixed label bounds for the common equations and groupings.
Use (19) first on the leaf observations with \(p_l=\bar h_j(l)\), \(r=i\).
The rows for (7) have blocks \(p_\nu(\mathcal J D^0_{i\lambda}\widehat z_{\nu,h_*})^{\mathsf T}\).
For the primary endpoint use the combinations (27) with \(r=\lambda\) only after this step.
For \(k,\mu\in O_1\) and anchor input actions \(H,R\) supported by \(e\) on both sides, this gives
\[
  \left|\sum_\nu p_\nu (H_{ik}z_{\nu,k})^{\mathsf T}\mathcal J
                  N_j K_{i\lambda}N_j R_{\lambda\mu}z_{\nu,\mu}\right|
                                    \le e^{20g_0}\sigma_* ,
  \qquad
        H_{ik}=L_i' H L_k,\quad R_{\lambda\mu}=L_\lambda' R L_\mu .
                                                                     \tag{30}
\]
Indeed the factors \(h_j(i)^{-1}\) and \(h_j(\lambda)^{-1}\) on the two minus components are paired by \(\mathcal J\) with the two factors in (29).
This use of the observations keeps all occurrences in one tuple and allows rows depending on its realized values.

In the fixed physical coordinates the coefficient of the selected summand \(C\) at \(k,\mu\) is
\[
       \mathcal B_k^{-1}\mathbf J C\mathbf J^{\mathsf T}S_\mu^{-1}
         =\Phi(L_k)\mathcal B_o^{-1}\mathbf J C
                             \mathbf J^{\mathsf T}S_o^{-1}L_\mu .
\]
This is (6) and its inverse formula.
By (26) it is a bounded sum of
\(\Phi(H_{ik})N_j K_{i\lambda} N_j R_{\lambda\mu}\).
The [physical contraction identity (11)](Yin_C_F0707_v1.md#observations) and (30) bound the derivative at every pair of physical endpoints in this assembled coefficient.
The [Gaussian coefficient test](Yin_C_F0720_v1.md#probe), at relative threshold \(e^{-g_0}\), costs at most \(k' n e^{-2g_0/k'}\) for \(k'\) probe groups.
Apply it before the selections on the polynomially many fixed endpoint and summand choices, conditional on the unprobed data with the masks fixed.
It bounds every derivative coefficient by \(e^{21g_0}\sigma_*\), including at zero by homogeneity.
Summing on the polynomially many coordinates and endpoints, undoing polarization on the original unit balls and using the finite lists contradicts the failed event.
This proves the required relative bound \(e^{400g_0}\) in probability at almost every prescribed level.

<a id="limit"></a>
## Determinant comparison

Take the [actual completion](Yin_C_F0694_v1.md#statement) \(N_z\) and its changed middle square \(A\), using the fixed changes and the middle blocks of (6).
Use [the stack with site multipliers](Yin_C_F0757_v1.md#statement) for \(1,h_j,\bar h_j\) with the actual physical insertion and extraction above.
All their component changes belong to the individual algebras by (4)–(6).
For the products in its pairing argument the directions extended by zero to the full channels lie in the original individual active corners, since each component is a fixed individual action between those selectors after the changes.
For the transposed minus component first take its flip.
The [fixed ideal inclusions](Yin_C_F0707_v1.md#observations) therefore give the required membership, with bounded coefficients in fixed bases.
In particular no full noise identity is needed there.
Take the conjugation-invariant exclusion of that estimate, enlarged to contain the axes outside \(O_1\) and all the kernel images there with those multipliers.
The dimension is \(o(n)\) in probability and the exclusion is independent of level.
Add at most three real exclusions to make the remaining site dimension \(N\) divisible by four.
Use a real isometry from these \(N\) coordinates and the active insertions \(\iota,\kappa\) on this isometry.
Write
\[
                  D^0=\kappa^* A\iota,\qquad
                  Z^{\rm act}=\iota^* A^{-1}\kappa .
\]
Then \(Z^{\rm act}\) is the corresponding compression of \(X\) by [the projected source equations](Yin_C_F0757_v1.md#sources).
The diagonal copies of all constant factors are unchanged before compression.
Their nullities are sublinear by the individual singular laws, so the [complementary square argument](Yin_C_F0707_v1.md#observations) gives \(\dim\ker X=o(n)\).

The paired center has both corners in the finite anchor lists before the site compression, after omitting \(D_*^c\).
In fact each physical coefficient \(M_{j,ik}\) satisfies
\[
     \Pi\mathcal B_i M_{j,ik} S_k\Pi
        =\Pi\mathcal B_o\Phi(L_i') M_{j,ik} L_k' S_o\Pi ,
\]
by (6), and the same holds for \(N_0\) at \(i=k\).
The expression between the anchor changes is already a path between the anchor selectors.
The correction in the completion vanishes after compression by the kernel exclusions.
With the real site isometry the two resulting corners are precisely \(D^0\) and \((D^0)^{\mathsf T}\), since the paired entries and changes reverse under the flip with site transpose.
Each coefficient in the finite expansion has bounded scalar multipliers on the entries of finitely many original letters and bounded diagonal terms.
Its squared Hilbert–Schmidt norm divided by \(n\) is tight by the second moment bound, also after the compression.
In particular the sum of positive logarithms over any \(o(n)\) largest singular values is \(o(n)\) in probability by concavity of \(\log(1+t)\) on the squares.
This step allows general bounded entrywise multipliers with no bound on a factorization of their site matrices.

On an active diagonal layer of the full changed middle square the original fixed representative is multiplied on the left by a block diagonal site matrix of determinant of modulus one, bounded with its inverse, by (4)–(6).
The plus input change has identity diagonal.
Use the [ordinary cutoffs and products](Yin_C_F0627_v1.md#ordinary) on the fixed representative, transferring them to the full square if necessary by interlacing and the positive tail on all entries.
Replace the bottom excluded singular values by ones in the singular coordinates.
The repaired matrix and its inverse satisfy the positive logarithmic tail bound and its log determinant in modulus is the retained log product.
The additional left change preserves these assertions.
The rank cost is the number of replacements, plus at most twice the layer order times the final exclusion dimension when comparing to the compressed block padded by zeros.
The [two interlacing comparisons (13)](Yin_C_F0694_v1.md#tails) give both retained tails and the same log product up to \(o(n)\) with the corresponding increased cutoffs.

Apply the [paired algebra and site grouping](Yin_C_F0707_v1.md#determinant) at \(o\) with the four corner lists above.
They have the bounded multiplication, flip and reverse expressions required in the maximum volume argument there.
The [complementary minor computation](Yin_C_F0707_v1.md#minors) applies since (6) preserves the flags with unchanged constant diagonal blocks.
Together with the two tail estimates this gives the comparison of the determinant maximum at sufficiently large sublinear rank by [the varying algebra estimate](Yin_C_F0692_v1.md#statement).
The common degree clearing for the entries of (6) and their inverses gives degree \(O(1+n-N)\) for the inverse polynomial after clearing.
In the [level comparison](Yin_C_F0707_v1.md#levels) the extra prefactor has modulus one by (5).
For rank \(k\) increments the cleared denominator degree is \(O(k+1)\), by the same minor expansion using the bounded common clearing.
The individual phases, the selection of intermediate sites and the site isometry are all independent of level.

Use the [coupled rank reduction](Yin_C_F0690_v1.md#statement) on the initial \(X\) with both slots halved.
The derivative test and the nullity bound give logarithmic cost \(O(g_0)\) at rank \(2a\).
This bound transfers to \(Z^{\rm act}\) by the real isometry.
For larger ranks [the stack estimate](Yin_C_F0757_v1.md#transfer) gives (7) of the rank reduction.
Its reduction to \(O(\log n)\) costs \(o(n)\), and the remaining comparison costs \(O((1+g_0)\log n)=o(n)\).
Thus the determinant maximum costs only \(o(n)\) at the common sufficient sublinear rank.

All probability estimates were at prescribed regular levels.
Exclude the null sets for the physical inverse and transversality by the finite empirical spectrum, Gaussian tests and Fubini, including the finitely many corners of each fixed-size experiment with the prescribed border widths.
Use the [finite rank and polynomial measurability conventions](Yin_C_F0583_v1.md#convention).
Integration and Markov's inequality give exceptional area tending to zero in probability on regular compact sets.
From each subsequence select a further deterministic one with almost sure vanishing of the exceptional areas and relative rank losses and with the ordinary tails on a compact exhaustion.
The [ordinary and free determinant comparison](Yin_C_F0694_v1.md#degree) and [passage from area](Yin_C_F0703_v2.md#limit) give convergence in local planar area of the log determinant of \(R(W)-z\) divided by \(mn\), up to a common scalar, to the free potential.
The [centered kernel bound](Yin_C_F0510_v1.md#centering) gives local uniform integrability after subtracting the unit disk averages and bounds the remaining constants by convergence in area to a finite almost everywhere function.
Distributional Laplacians give vague convergence to the free Brown probability and hence weak convergence.
The same kernel bound gives convergence in all the centered local norms and in every positive finite moment of their errors.
The subsequence criterion and bounded continuous tests give the stated probability and mean conclusions.

## Current assessment

[Selected decision](#decision-phase-norm-limit-reviewed)

## Assessment history

### Decision phase-norm-limit-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:52 |
| status | open |
| reason | The proposed argument uses the physical terminal estimates twice, keeping the ordinary and pure responses at the same exchange. The active coordinates leave every constant diagonal layer unchanged. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Limit and centered moments](#statement) | All flags, original zero diagonal and pairwise lines with the stated scalar norm bounds. |
| argument | [Prescribed data](#argument) | Regular and ordinary sites, probes and the order of the preliminary exposures. |
| argument | [Responses](#response) | Two targets through the active corners. |
| argument | [Primary packets](#packets) | A common represented leaf on all axes. |
| argument | [Fresh directions](#fresh) | The last physical letter, pure discrepancy and drift images. |
| argument | [Interpolation](#correction) | Corrections and the prescribed reverse distribution. |
| argument | [First comparison](#derivative) | Physical inverse, probes and derivative tests. |
| argument | [Classes](#classes) | Spanning by products assigned to individual letters. |
| argument | [Two ends](#exchange) | The two orders of the resolvent and recovery of represented rows. |
| argument | [Common member](#section) | Positive sections, both contractions and the passage to all coefficient directions. |
| argument | [Volume and levels](#limit) | The actual completion, sublinear exclusions, determinant comparison, probability limit and centered moments. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample question. |
| dependency | [the array hypotheses and the norm bound (1)](Yin_C_F0768_v1.md#statement) | Fixed hypotheses on phases and letters. |
| support | [arbitrarily small phase differences](Yin_C_F0768_v1.md#example) | Example of the scope only. |
| dependency | [paired paths (3)](Yin_C_F0768_v1.md#paths) | Local and crossing directions, signs and flip. |
| dependency | [active decompositions and changes (4)–(6)](Yin_C_F0768_v1.md#projection) | Idempotents, reference corners and physical coordinates. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Empty active projection. |
| dependency | [the observation (7)](Yin_C_F0768_v1.md#most) | Observation, forces and error conventions. |
| dependency | [the exterior construction (14)](Yin_C_F0768_v1.md#exterior) | Reserve and first range depending only on the indicated data. |
| dependency | [the conclusions (19)](Yin_C_F0768_v1.md#terminal) | Use on the primary drives and two sets of actual measured rows. |
| dependency | [near-full primary representation](Yin_C_F0755_v1.md#pools) | Two cuts and near-full spans. |
| dependency | [the two-leaf assignment conventions](Yin_C_F0631_v1.md#changes) | Additional rows at the alternative. |
| dependency | [primary box bound](Yin_C_F0630_v1.md#grids) | Uniform injections and positive grids. |
| dependency | [bounds at the chosen level](Yin_C_F0720_v1.md#corner) | A common base and the relative Boolean inequality at one level. |
| dependency | [packing argument for center vectors](Yin_C_F0755_v1.md#centers) | Coverage of primary profiles. |
| dependency | [the two-leaf calculation](Yin_C_F0696_v1.md#reverse) | Averaging with two deletion leaves. |
| dependency | [candidate cutoff](Yin_C_F0441_v1.md#sampling) | Primary increments at a changed site. |
| dependency | [directional count for the actual fresh vectors](Yin_C_F0683_v1.md#fresh) | Stabilized span at prescribed accuracy. |
| dependency | [the single target correction](Yin_C_F0696_v1.md#correction) | Exact correction at one site. |
| dependency | [common span selection](Yin_C_F0631_v1.md#pilot) | Pilot selection. |
| dependency | [adaptive table test](Yin_C_F0631_v1.md#tables) | Interpolation table at a chosen member. |
| dependency | [variable count](Yin_C_F0696_v1.md#count) | Number of remaining input variables. |
| dependency | [interpolation count](Yin_C_F0696_v1.md#interpolation) | Polynomial restriction and logarithmic rank comparison. |
| dependency | [complementary square argument](Yin_C_F0707_v1.md#observations) | Physical insertion, extraction and complementary square nullity. |
| dependency | [finite derivative list](Yin_C_F0690_v1.md#derivative) | Polarization list and the required derivative comparison. |
| dependency | [single Gaussian tuple](Yin_C_F0720_v1.md#derivative) | A single tuple of masked probes. |
| dependency | [the signed reference](Yin_C_F0653_v1.md#signed) | Signed classes and their selectors. |
| dependency | [Boolean derivative inequality (8)](Yin_C_F0664_v1.md#derivative) | Boolean differentiation with grouped rows and two additional leaves. |
| dependency | [residue and rank argument](Yin_C_F0630_v1.md#dimensions) | Border width and residue. |
| dependency | [positive returns](Yin_C_F0755_v1.md#returns) | Reversible return and common representation. |
| dependency | [incident record dependence](Yin_C_F0755_v1.md#menu) | Exposed centers and prediction dimensions. |
| dependency | [Gaussian coefficient test](Yin_C_F0720_v1.md#probe) | Coefficient recovery from the single tuple. |
| dependency | [actual completion](Yin_C_F0694_v1.md#statement) | The physical upper triangular completion. |
| dependency | [the stack with site multipliers](Yin_C_F0757_v1.md#statement) | Additional multipliers on the site formulas. |
| dependency | [the projected source equations](Yin_C_F0757_v1.md#sources) | Kernel and cokernel terms in physical inverse recovery. |
| dependency | [ordinary cutoffs and products](Yin_C_F0627_v1.md#ordinary) | Retained products and log tails. |
| dependency | [two interlacing comparisons (13)](Yin_C_F0694_v1.md#tails) | Rank costs before and after the unit determinant factors. |
| dependency | [paired algebra and site grouping](Yin_C_F0707_v1.md#determinant) | Coefficient algebra and paired directions. |
| dependency | [complementary minor computation](Yin_C_F0707_v1.md#minors) | Exceptional permutations and degrees. |
| dependency | [the varying algebra estimate](Yin_C_F0692_v1.md#statement) | Determinant comparison at sufficient sublinear rank. |
| dependency | [level comparison](Yin_C_F0707_v1.md#levels) | Clearing denominators and normalization. |
| dependency | [coupled rank reduction](Yin_C_F0690_v1.md#statement) | Coupled reduction to logarithmic rank. |
| dependency | [the stack estimate](Yin_C_F0757_v1.md#transfer) | Transfer of the simultaneous stack estimate. |
| dependency | [finite rank and polynomial measurability conventions](Yin_C_F0583_v1.md#convention) | Finite choices at each level. |
| dependency | [ordinary and free determinant comparison](Yin_C_F0694_v1.md#degree) | Finite and affiliated log determinant identities. |
| dependency | [passage from area](Yin_C_F0703_v2.md#limit) | Subsequence and exceptional area argument. |
| dependency | [centered kernel bound](Yin_C_F0510_v1.md#centering) | Uniform centered norms and continuity of the kernel. |

### Decision phase-norm-limit-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:01 |
| status | proved |
| reason | The independent review verifies the physical noise and drift in the prescription, use of the same exchange at both corrections, the comparison through the actual singular samples and the centered norm and moment limits. All strict flags are allowed with the stated separate phase norm bounds and zero diagonal. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Limit and centered moments](#statement) | All flags, original zero diagonal and pairwise lines with the stated scalar norm bounds. |
| argument | [Prescribed data](#argument) | Regular and ordinary sites, probes and the order of the preliminary exposures. |
| argument | [Responses](#response) | Two targets through the active corners. |
| argument | [Primary packets](#packets) | A common represented leaf on all axes. |
| argument | [Fresh directions](#fresh) | The last physical letter, pure discrepancy and drift images. |
| argument | [Interpolation](#correction) | Corrections and the prescribed reverse distribution. |
| argument | [First comparison](#derivative) | Physical inverse, probes and derivative tests. |
| argument | [Classes](#classes) | Spanning by products assigned to individual letters. |
| argument | [Two ends](#exchange) | The two orders of the resolvent and recovery of represented rows. |
| argument | [Common member](#section) | Positive sections, both contractions and the passage to all coefficient directions. |
| argument | [Volume and levels](#limit) | The actual completion, sublinear exclusions, determinant comparison, probability limit and centered moments. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample question. |
| dependency | [the array hypotheses and the norm bound (1)](Yin_C_F0768_v1.md#statement) | Fixed hypotheses on phases and letters. |
| support | [arbitrarily small phase differences](Yin_C_F0768_v1.md#example) | Example of the scope only. |
| dependency | [paired paths (3)](Yin_C_F0768_v1.md#paths) | Local and crossing directions, signs and flip. |
| dependency | [active decompositions and changes (4)–(6)](Yin_C_F0768_v1.md#projection) | Idempotents, reference corners and physical coordinates. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Empty active projection. |
| dependency | [the observation (7)](Yin_C_F0768_v1.md#most) | Observation, forces and error conventions. |
| dependency | [the exterior construction (14)](Yin_C_F0768_v1.md#exterior) | Reserve and first range depending only on the indicated data. |
| dependency | [the conclusions (19)](Yin_C_F0768_v1.md#terminal) | Use on the primary drives and two sets of actual measured rows. |
| dependency | [near-full primary representation](Yin_C_F0755_v1.md#pools) | Two cuts and near-full spans. |
| dependency | [the two-leaf assignment conventions](Yin_C_F0631_v1.md#changes) | Additional rows at the alternative. |
| dependency | [primary box bound](Yin_C_F0630_v1.md#grids) | Uniform injections and positive grids. |
| dependency | [bounds at the chosen level](Yin_C_F0720_v1.md#corner) | A common base and the relative Boolean inequality at one level. |
| dependency | [packing argument for center vectors](Yin_C_F0755_v1.md#centers) | Coverage of primary profiles. |
| dependency | [the two-leaf calculation](Yin_C_F0696_v1.md#reverse) | Averaging with two deletion leaves. |
| dependency | [candidate cutoff](Yin_C_F0441_v1.md#sampling) | Primary increments at a changed site. |
| dependency | [directional count for the actual fresh vectors](Yin_C_F0683_v1.md#fresh) | Stabilized span at prescribed accuracy. |
| dependency | [the single target correction](Yin_C_F0696_v1.md#correction) | Exact correction at one site. |
| dependency | [common span selection](Yin_C_F0631_v1.md#pilot) | Pilot selection. |
| dependency | [adaptive table test](Yin_C_F0631_v1.md#tables) | Interpolation table at a chosen member. |
| dependency | [variable count](Yin_C_F0696_v1.md#count) | Number of remaining input variables. |
| dependency | [interpolation count](Yin_C_F0696_v1.md#interpolation) | Polynomial restriction and logarithmic rank comparison. |
| dependency | [complementary square argument](Yin_C_F0707_v1.md#observations) | Physical insertion, extraction and complementary square nullity. |
| dependency | [finite derivative list](Yin_C_F0690_v1.md#derivative) | Polarization list and the required derivative comparison. |
| dependency | [single Gaussian tuple](Yin_C_F0720_v1.md#derivative) | A single tuple of masked probes. |
| dependency | [the signed reference](Yin_C_F0653_v1.md#signed) | Signed classes and their selectors. |
| dependency | [Boolean derivative inequality (8)](Yin_C_F0664_v1.md#derivative) | Boolean differentiation with grouped rows and two additional leaves. |
| dependency | [residue and rank argument](Yin_C_F0630_v1.md#dimensions) | Border width and residue. |
| dependency | [positive returns](Yin_C_F0755_v1.md#returns) | Reversible return and common representation. |
| dependency | [incident record dependence](Yin_C_F0755_v1.md#menu) | Exposed centers and prediction dimensions. |
| dependency | [Gaussian coefficient test](Yin_C_F0720_v1.md#probe) | Coefficient recovery from the single tuple. |
| dependency | [actual completion](Yin_C_F0694_v1.md#statement) | The physical upper triangular completion. |
| dependency | [the stack with site multipliers](Yin_C_F0757_v1.md#statement) | Additional multipliers on the site formulas. |
| dependency | [the projected source equations](Yin_C_F0757_v1.md#sources) | Kernel and cokernel terms in physical inverse recovery. |
| dependency | [ordinary cutoffs and products](Yin_C_F0627_v1.md#ordinary) | Retained products and log tails. |
| dependency | [two interlacing comparisons (13)](Yin_C_F0694_v1.md#tails) | Rank costs before and after the unit determinant factors. |
| dependency | [paired algebra and site grouping](Yin_C_F0707_v1.md#determinant) | Coefficient algebra and paired directions. |
| dependency | [complementary minor computation](Yin_C_F0707_v1.md#minors) | Exceptional permutations and degrees. |
| dependency | [the varying algebra estimate](Yin_C_F0692_v1.md#statement) | Determinant comparison at sufficient sublinear rank. |
| dependency | [level comparison](Yin_C_F0707_v1.md#levels) | Clearing denominators and normalization. |
| dependency | [coupled rank reduction](Yin_C_F0690_v1.md#statement) | Coupled reduction to logarithmic rank. |
| dependency | [the stack estimate](Yin_C_F0757_v1.md#transfer) | Transfer of the simultaneous stack estimate. |
| dependency | [finite rank and polynomial measurability conventions](Yin_C_F0583_v1.md#convention) | Finite choices at each level. |
| dependency | [ordinary and free determinant comparison](Yin_C_F0694_v1.md#degree) | Finite and affiliated log determinant identities. |
| dependency | [passage from area](Yin_C_F0703_v2.md#limit) | Subsequence and exceptional area argument. |
| dependency | [centered kernel bound](Yin_C_F0510_v1.md#centering) | Uniform centered norms and continuity of the kernel. |
| review | [Independent review](../audits/reviews/Yin_R_F0773_v1.md#finding) | Independent review of the singular sample limit under phase norm bounds with arbitrary strict flags. |
