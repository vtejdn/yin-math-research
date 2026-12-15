---
author: Yin
---

# Excluding aligned singular vectors by doubling a small part of the physical space

<a id="statement"></a>
## An exclusion at an independent planar level

Use the [independent arrays, R1 realizations and normalized monic blocks](Yin_C_F0406_v1.md#statement), including fixed matrix polynomials.
Take a uniform independent level \(w\) on a positive-area Borel patch \(E\) of the [compact exhaustion](Yin_C_F0394_v4.md#compression), with fixed block pattern and fixed active colors in a nonconstant block.
Assume (L-off) and for every color
\[
                 N^{-1}\sum_i\log(1+|W_{j,ii}|)\to0
                                           \quad\text{in probability}.
\]
Work on the full inputs or on a deterministic principal restriction of size \(n=N-O(1)\), using the original scaling for the pencil and for all compressions.
Write \(W_j\) for these restricted inputs.
A common deterministic diagonal unitary conjugation is allowed before starting.
Use only active colors in the block formulas, indexed by \(1\le j\le g\).
Assume for fixed signs \(\sigma_j\) the mean condition (1) of [the defect estimate](Yin_C_F0412_v1.md#statement), and the coefficient identities
\[
       S B_j=\sigma_j B_j^{\mathsf T}S,\quad S^{\mathsf T}=\tau S,\quad
          K_j=S B_j,\qquad
          A=S\otimes I_n+\sum_j K_j\otimes W_j,\qquad \tau\in\{1,-1\}.
\]
Here \(B_j=B_j(w)\) are the normalized block coefficients, and \(S=S(w)\) is Borel with \(S,S^{-1}\) bounded.
Use compact bounds with all active coefficient norms bounded below.
The noise tuple is irreducible.
Put \(E_j=W_j-\sigma_j W_j^{\mathsf T}\).

Fix \(b>0\), \(r_n=o(n)\) and deterministic \(p_n\ge1\) with \(\log p_n=o(n)\).
The probability of the following simultaneous conditions tends to zero.
There are \(q\)-square invertible \(T,G\), a set \(F\) of at most \(r_n\) sites, and vectors \(y,z\), such that
\[
 \begin{split}
     \|y\|=1,\quad \|z\|,\|T^{\pm1}\|,\|G^{\pm1}\|&\le p_n,\\
     \|Ay\|+\|A^{\mathsf T}z\|+\|\pi_{F^c}(y-Tz)\|&\le e^{-bn},\\
                       \max_j\|K_j T-GK_j\|&\le e^{-bn},                \tag{1}\\
       \nu_{\exp(-bn)}
         \left((G^{-1}ST-S)\otimes I_n+\sum_j K_j\otimes E_j\right)
                                                           &\le r_n .   \tag{2}
 \end{split}
\]
Use site order and channel matrices at every site when the tensor identity is suppressed.
Here \(\nu_t\) counts singular values strictly greater than \(t\).
Neither the set \(F\) nor the four witnesses need be chosen independently of the level.
The assertion holds on arbitrary subsequences satisfying the assumptions.

<a id="canonical"></a>
## A common change of channels

Suppose otherwise along a subsequence with failure probability bounded below positively.
Throughout the proof an exponentially small error means a norm bounded by \(e^{-\alpha n}\) for a fixed \(\alpha>0\), which may decrease finitely many times.
A subexponential bound means at most \(e^{o(n)}\) with deterministic rates on the events used.
All assertions with probability tending to one can be intersected with the failure.
By [the prefix bounds](Yin_C_F0406_v1.md#prefix), or directly by the diagonal hypothesis and the second moments of the off-diagonal entries, all input norms have subexponential bounds outside probability tending to zero.
The diagonal hypothesis implies (D-trunc) by the scalar bound of the truncated square by a constant times \(\log(1+|x|)\), convergence in probability and boundedness of the truncated averages.
A restriction of bounded codimension does not affect these conditions.
When applying results with second absolute moment \(1/n\), multiply entries by \(\sqrt{N/n}\), dividing noise coefficients by the same factor.
For the defect estimate only independence, Hermitian symmetry and the two negligibility conditions are used, so its proof applies in the original scaling as well.

Apply [the common range and shift](Yin_C_F0412_v1.md#statement) to (2).
Use its notation \(I,O,P,F_j,\mathcal L,d_j\), with \(I\) deterministic and \(O=I^c\).
In particular the shifts tend to zero, are independent of the level, and use only diagonals and deterministic data.
Write
\[
       D=S+\sum_j d_jK_j,\qquad
       \widetilde D=S+\sum_j\sigma_j d_jK_j .
\]
Equation (3) of that estimate gives \(G^{-1}ST-S+\sum_j(1-\sigma_j)d_jK_j\) exponentially small.
Together with (1) this says that the pair \((T,G)\) solves to exponentially small error
\[
                    K_j T=G K_j,\qquad DT=G\widetilde D .               \tag{3}
\]

At \(d=0\) the kernel of the linear system (3) is exactly the line spanned by \((I_q,I_q)\).
Indeed \(ST=GS\) reduces the other equations to commutation with the irreducible tuple.
The next singular value of this linear map on pairs has a uniform positive lower bound by compactness, also for small \(d\).
Use Hilbert--Schmidt coordinates and choose a unit minimizing pair measurably, using the first nonzero projection of a coordinate vector onto the bottom right singular space.
The minimum is exponentially small on the failure by normalization of the original pair.
The original pair lies within exponentially small error of a scalar multiple of the chosen pair by the uniform gap.
The scalar and its reciprocal have subexponential bounds by (1).
Moreover the chosen pair approaches the scalar line uniformly as \(d\to0\) by comparison with the system at zero.

Transposition interchanges solutions by \((T,G)\mapsto(G^{\mathsf T},T^{\mathsf T})\), since \(K_j^{\mathsf T}=\tau\sigma_j K_j\) and \(D^{\mathsf T}=\tau\widetilde D\).
The same operation preserves the combined residual norm.
The part antisymmetric under the interchange is perpendicular to the scalar line, where the map remains uniformly bounded below.
Consequently averaging the chosen pair with its interchange changes it by exponentially little on the failure.
Use this average as the new \(T,G\), so
\[
             G=T^{\mathsf T},\qquad
             \|T\|+\|T^{-1}\|+\|G\|+\|G^{-1}\|\le C_0 .                 \tag{4}
\]
These choices depend only on \(w\), the diagonal data and deterministic specifications.
Set both matrices to identities outside a fixed sufficiently large bound in (4).
Absorb the preceding scalar into \(z\).
Equations (1) still hold with exponentially small errors and subexponential bounds.
All choices of the original witnesses can be made measurably for this argument.
For instance the feasible sets for each \(F\) are compact in finite dimension using the inverse bounds as lower singular bounds and the continuous singular value test in (2).
One can take the first feasible \(F\), then nested closed boxes of shrinking diameter meeting its feasible set, testing nonemptiness by minima of the constraint violations on compact boxes.

<a id="copies"></a>
## Two Hermitian input tuples

Use \(W_j^{(1)}=W_j\) and
\[
               W_j^{(2)}=\sigma_j W_j^{\mathsf T}
                                  +(1-\sigma_j)d_j I_n .
\]
Both tuples are Hermitian.
Complete the second tuple by copying inactive colors if necessary for the original R1 evaluation.
Write \(A_l=S\otimes I_n+\sum_j K_j\otimes W_j^{(l)}\), so \(A_1=A\).
By (3),
\[
        A_2 T=G\tau A_1^{\mathsf T}+\text{exponentially small error},
         \qquad
        G^{-1} A_2=\tau(G^{-1} A_1)^{\mathsf T}
                              +\text{exponentially small error}.        \tag{5}
\]
Indeed the constant term in \(A_2T\) is
\(ST+\sum_j (1-\sigma_j)d_j K_jT=GS\) up to that error and the noise coefficients obey (3).
Use (4) for the second identity.
In particular \(A_1y\) and \(A_2 Tz\) are exponentially small.

Enlarge the physical space \(\mathcal L\subset\mathbb C^O\) from the defect estimate by the ranges of \((W_j^{(l)})_{O,I}\) for both tuples and their entrywise conjugates.
It still has dimension \(o(n)\).
It uses only the diagonals and entries touching \(I\), hence is independent of the strict upper entries within \(O\), jointly with the level.
On the failure the ordinary output on \(O\) of \(A_1-A_2\) is the sum of three terms:
\[
 \begin{array}{l}
     \text{a map with range in }\mathbb C^q\otimes\mathcal L,\\
     \text{a map supported on the output sites }P,\\
     \text{a map of exponentially small norm}.
 \end{array}                                                            \tag{6}
\]
Indeed apply the second estimate in (3) of [the defect result](Yin_C_F0412_v1.md#statement) on \(O\), including the exceptional edges on \(P\times P\), and use the enlargement for the remaining columns.
The same is true for the adjoint, since the input differences are Hermitian and the matrices \(F_j-(1-\sigma_j)d_jI_O\) have transpose sign \(-\sigma_j\).
More explicitly, in each channel entry the projected estimate for the conjugate array follows by conjugating the original estimate since \(\mathcal L\) is closed under conjugation.
On replacing \(K_j\) by \(K_j^*\) one must also account for the signs on conjugating the physical matrices.
They satisfy \(\overline{F_j-(1-\sigma_j)d_jI_O}=-\sigma_j(F_j-(1-\sigma_j)d_j I_O)\) and \(K_j^*=\tau\sigma_j\bar K_j\).
Thus each new sum on \(O\) is \(-\tau\) times the conjugated sum.
All range assertions restrict to fewer sites by restricting the physical space of outputs.

<a id="reserve"></a>
## Selecting the doubled sites before restoring the border

From the ordinary sites \(O\) take a uniformly random ordered reserve of length \(l_n\to\infty\) very slowly, independently of data and level, among deterministic good sites.
Here the supplied sets of good sites have size \(n-o(n)\).
Every such site satisfies the [fresh-row bounds](Yin_C_F0406_v1.md#selection) in all active colors at all but \(o(n)\) incident positions uniformly.
These sets exist by (L-off).
Impose deterministic \(o(n)\) bounds outside probability tending to zero on \(|P|\) and on the number of sites with any \(|W_{j,ii}|>1\) by the median construction and (D-trunc).
Use \(r_n\) for the bound on \(|F|\).
Take \(l_n=o(n)\) with its product with each of these fractions tending to zero.
Since the failure and its witnesses are fixed before sampling, the reserve misses all three exceptional sets except with probability tending to zero on the failure.

Let \(B\) be the ordinary sites outside the reserve.
Compute \(P_B\) by the same test as \(P\) on edges within \(B\), so \(P_B=P\) on the avoidance event.
Start with \(P_B\) and all sites of \(B\) with a diagonal exceeding one in modulus.
On \(B\) use the [exterior construction](Yin_C_F0411_v1.md#exterior) with the restriction of \(\mathcal L\), zero-diagonal first inputs, and this starting set.
Rescale the entries and coefficients as above using \(|B|\) in place of \(n\).
Conditional on the reserve, the inputs on \(B\) satisfy the required normalization and (L-off) uniformly, since \(|B|/N\to1\).
Use a sufficiently slowly decreasing fraction \(\theta_n\downarrow0\) so the exterior estimate holds with probability tending to one and \(\lfloor\theta_n |B|\rfloor\) is larger than \(r_n\) and twice the starting bound.
This is possible by the result for each fixed small fraction with the uniform rate in the recurrence there, using successive fixed fractions on sufficiently late size intervals.
Use an empty set on failed construction or oversized starting data.
Denote the resulting set by \(T_0\subset B\).
It has size \(o(n)\) and was chosen without the level and without any edge from the reserve to \(B\).

Set \(h=y-Tz\).
Its norm is subexponential, and \(A_1h\) has ordinary output of the form (6) applied to a subexponentially bounded vector, up to exponentially small residual, by (5).
On deleting the reserve the contribution from its columns is exponentially small because the reserve misses \(F\).
Multiply by \(S^{-1}\).
On \(B\) the columns from \(I\) give outputs in the enlarged space.
The ordinary equations now have drift identity, coefficients \(B_j\) with the indicated rescaling, and bounded diagonal part except on the starting set.
Unbounded diagonal outputs there may be included with the unrestricted outputs on that set.
The ordinary input off \(F\) is exponentially small.
Thus [the exterior recurrence](Yin_C_F0411_v1.md#recurrence) gives
\[
                \|\pi_{(I\cup T_0)^c}h\|
                                  \le e^{-\alpha n}                     \tag{7}
\]
for some fixed \(\alpha>0\).
For clarity, the equation on \(B\) has the translated term in the restriction of \(\mathcal L\), the error supported on the starting set, and a remaining residual of exponentially small absolute norm.
In the recurrence use that norm for \(\lambda\), zero for the separate operator error, and the norm off \(F\) for \(\lambda'\).
The polynomial loss in that estimate is harmless, and the reserve itself has exponentially small norm.
This use of the recurrence requires no compression bound and does not use \(F\) to select \(T_0\).

<a id="double"></a>
## The compressed matrix and its transpose

In the physical sum of two copies of \(\mathbb C^n\), keep at every site the plus coordinate \((e_i,e_i)/\sqrt2\), and at the sites \(I\cup T_0\) keep also the minus coordinate \((e_i,-e_i)/\sqrt2\).
Use these real orthonormal coordinates.
Write \(V\) for their span and \(J\) for exchange of copies, which is diagonal in this basis with signs plus and minus.
Use the monic block \(M(V)\) on the orthogonal compression to \(V\) of the direct sums \(W_j^{(1)}\oplus W_j^{(2)}\).
Define
\[
                       M_0=J(G^{-1} S) M(V),                            \tag{8}
\]
where the exchange acts on the physical factor and the channel operator acts at every retained site.
The ordinary sites are the plus coordinates on \(O\), ending with the ordered reserve.
The additional coordinates are the plus coordinates on \(I\) and all retained minus coordinates.

By (7) the pair \((y,Tz)\) is exponentially close to the retained space in all channels.
Its norm is at least one and its two residuals are exponentially small by (5).
The full direct sum has subexponential norm, so projection gives
\[
               s_1(M_0)\le e^{-\alpha' n},\qquad
               \|M_0-\tau M_0^{\mathsf T}\|\le e^{-\alpha' n}           \tag{9}
\]
for some fixed \(\alpha'>0\).
Indeed in the full sum, exchange after the two channel transformations gives the off-diagonal blocks \(G^{-1}A_2,G^{-1}A_1\), which have the required transpose identity by (5).
The real compression commutes with exchange and preserves this identity to the same accuracy.
For \(\tau=-1\), invertibility of the skew \(S\) implies \(q\) is even, so the full dimension of (8) is even.

<a id="bounds"></a>
## The compression and spread tests at every fixed restriction

Use the event of the original failure with the successful high probability and avoidance tests above as \(\mathcal E_n\).
It retains probability bounded below along the proposed subsequence.
Delete the last \(u\) ordinary sites for each fixed \(u\), without changing the doubled set or the transformations.
The ordinary size parameter of [the restoration result](Yin_C_F0410_v1.md#statement) is \(|O|=n-o(n)\), so all fixed positive exponential estimates transfer by reducing exponents.
If needed pass to a subsequence of strictly increasing ordinary sizes.

We check the logarithmic bounds in the joint law before restricting to \(\mathcal E_n\).
Pass to a further subsequence on which the diagonal condition holds almost surely.
The [positive logarithmic tails](Yin_C_F0394_v4.md#proof), equation (6) there, hold for each input and hence for both copies and their direct sum, with normalization \(n\).
Indeed transposition and signs preserve singular values and the extra scalar shifts are bounded and tend to zero, with deterministic bounds by their construction.
Use singular value restriction for principal matrices and count the two copies separately.
The full positive sums are \(O(n)\), and the maximum positive log is \(o(n)\).
All these bounds hold for arbitrary physical compressions of the sum with the same normalization.

The [joint characteristic polynomial bound](Yin_C_F0394_v4.md#compression), equation (8) there, applies to the monic block on each physical compression chosen independently of \(w\).
The reason is that it uses Hermitian inputs of any finite size in the same R1 realization, the full flag of that level, and the just verified tail bounds.
In particular no Wigner independence on the direct sum is needed.
There are at most \(2n\) physical dimensions, so the normalized negative log sum is bounded in \(L^2(E)\) pathwise by one eventually finite bound uniform in all such spaces.
For small spaces of dimension at most \(\eta n\) the normalized integral tends to zero uniformly in the iterated limit of large sizes and then \(\eta\downarrow0\).
The new channel transformation and exchange in (8) cost at most a fixed constant per singular value in these sums.
Consequently (1) of the restoration result holds by conditional Markov in the level and truncation at one, with a common bound for all fixed \(u\).
The norm condition there follows from the maximum positive logs.

For spread first use the untransformed monic matrix.
At each fixed restriction the ordinary sites are \(O_u\), the remaining part of \(O\).
Use \(X_j\) there with the factor \(\sqrt{N/|O_u|}\), and the reciprocal scaling on \(B_j\).
Condition on the reserve, those edges incident to \(I\), all diagonals and the level.
The restriction of \(\mathcal L\) and the coefficients are then fixed independently of the ordinary strict upper entries, whose conditions hold uniformly in the reserve.
We verify [the ordinary output formula](Yin_C_F0411_v1.md#statement), equation (1) there.
For input \(x\) on the ordinary plus coordinates, the part with both indices ordinary uses \((W^{(1)}_j+W^{(2)}_j)/2\).
It is the first tuple plus a multiple of the difference.
The minus inputs on \(T_0\) contribute just the differences divided by two.
Thus all difference terms after channel multiplication have the form (6) above, now multiplied by \(S^{-1}\) on the left.
For the adjoint use the adjoint differences with \(S^{-*}\) on the input, again allowed in (6).
The extra columns at \(I\) map into the enlarged output space.
Take the exceptional set \(T_0\), which contains \(P\) and all large ordinary diagonal sites on the event under consideration.
The remaining diagonal drift is uniformly bounded with squared norm sum \(o(n)\) outside an event of probability tending to zero by (D-trunc).
This proves the required formula on both sides, even with zero auxiliary \(y_j\) in that formula.

The sets used in the small-compression hypothesis (2) of [the same spread result](Yin_C_F0411_v1.md#statement) are computed only from the ordinary inputs, the prescribed output space and \(T_0\), without the level.
They retain all additional coordinates.
Each corresponds to a physical subspace of dimension at most \(2\theta |O_u|+o(n)\).
The small-space integral bound gives that hypothesis by Markov in the level as in [the prefix test](Yin_C_F0406_v1.md#prefix), equation (6).
The joint spread conclusion thus holds for each fixed restriction.
The [bounded output change](Yin_C_F0411_v1.md#transform) applies to (8), since all ordinary coordinates use the same \(G^{-1} S\), and exchange is diagonal by signs on the remaining coordinates.

<a id="fresh"></a>
## Conditional borders on the reserve

For fixed \(u\) and \(h=1,2,2q\), restore the preceding \(h\) reserve sites to the restriction deleting the last \(u+h\).
Freeze the reserve, level, diagonals, all entries within \(B\) and all entries touching \(I\).
This fixes \(d_j,G,T,T_0\).
Freeze also all other entries except those joining these \(h\) sites to ordinary old sites outside \(T_0\) that obey the fresh-row cutoff for every restored site and active color.
In particular freeze the edges into \(T_0\), the internal edges and all entries needed for the old restriction.
The eligible positions are determined without inspecting the remaining edges.
The construction of \(T_0\) used only \(B\) and the preliminary frozen data, even on avoidance failure.
Thus the unfrozen entries retain their independent laws before imposing \(\mathcal E_n\), with \(n-o(n)\) eligible old sites in common.

Each random edge at restored \(a\) and eligible \(i\) appears only in the two ordinary plus blocks.
In that row the scalar input is
\[
                  (W_j)_{ai}-\tfrac12(E_j)_{ai} .
\]
In the column use its complex conjugate.
On \(\mathcal E_n\) one can replace \((E_j)_{ai}\) by the deterministic median entry \((A_j^{\rm med})_{ai}\) of [the matching construction](Yin_C_F0412_v1.md#matching), at error at most \(e^{-bn/2}\) since the reserve misses \(P\).
Here the notation \(A_j^{\rm med}\) refers to its matrices \(A_j\), distinct from the two block evaluations used in (5).
The total operator error of these replacements is exponentially small.
Use these median terms and the other frozen entries as the offsets of (3) in [the restoration result](Yin_C_F0410_v1.md#statement).
They and the new principal block have subexponential norm outside probability tending to zero, by the full input norm bounds, the median squared norm bound and (4).
Equivalently one can bound the frozen parts alone by the full Hilbert--Schmidt norms times a uniform constant plus the median contribution.
The fresh entries are the original \(W_{j,ai}\) times \(\sqrt{N/|O|}\).
Use \(\sqrt{|O|/N}\,G^{-1} K_j\) for the coefficients on both sides.
They have both joint kernel margins by irreducibility, compactness and (4).
The row bounds hold with the cutoff increased by the bounded normalization factor and if needed to \(|O|^{-1/4}\).
This verifies the conditional borders, with no conditioning on successful avoidance or alignment.

All hypotheses of [the restoration result](Yin_C_F0410_v1.md#statement) now hold.
Its transpose conclusions exclude (9) on \(\mathcal E_n\), contradicting the assumed positive probability.
This proves the assertion.

## Current assessment

[Selected decision](#decision-doubling-reviewed)

## Assessment history

### Decision doubling-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:10 |
| status | open |
| reason | A compression in real plus and minus coordinates retains the two proposed vectors and restores the transpose identity. Independent inspection of the construction and the probability estimates is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exclusion](#statement) | Simultaneous alignment, channel equations and small rank up to exponential error. |
| argument | [Channel choice](#canonical) | Selection from the diagonal data and level, transfer of the scale and the transpose of the pair. |
| support | [Input copies](#copies) | Shift identity, physical range, restriction and adjoint. |
| support | [Reserve](#reserve) | Avoidance, selection of sites without the level or reserved cross entries and use of the exterior recurrence. |
| support | [Compression](#double) | Real embedding, parity, residual and symmetry. |
| support | [Tests](#bounds) | Logarithmic bounds and spread on every fixed earlier restriction. |
| support | [Fresh entries](#fresh) | Conditional independence and offsets with the true row and reflected column. |
| dependency | [R1 blocks](Yin_C_F0406_v1.md#statement) | Hermitian inputs, level and diagonal condition. |
| dependency | [Prefixes](Yin_C_F0406_v1.md#prefix) | Normalization, norm bounds and integrated compression tests. |
| dependency | [Row choice](Yin_C_F0406_v1.md#selection) | Uniform good rows from the array Lindeberg assumption. |
| dependency | [Positive tails](Yin_C_F0394_v4.md#proof) | Equation (6) before taking sums and compressions. |
| dependency | [Characteristic polynomial](Yin_C_F0394_v4.md#compression) | Equation (8) on simultaneous Hermitian compressions at an independent level. |
| dependency | [Defect estimates](Yin_C_F0412_v1.md#statement) | Exceptional sites and edges, the common range and the real shifts. |
| dependency | [Exterior tests](Yin_C_F0411_v1.md#exterior) | Equations (4) and (5) with a prescribed small space of output directions. |
| dependency | [Spread](Yin_C_F0411_v1.md#statement) | Output formula, compression hypothesis, sources and left transformations. |
| dependency | [Restoration](Yin_C_F0410_v1.md#statement) | Border hypotheses, nested restrictions and both approximate transpose conclusions. |

### Decision doubling-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:16 |
| status | proved |
| reason | The common real compression retains the two proposed vectors and permits restoring reserved sites with the actual independent edges. Independent review confirms all bounds for the joint exclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exclusion](#statement) | Simultaneous alignment, channel equations and small rank up to exponential error. |
| argument | [Channel choice](#canonical) | Selection from the diagonal data and level, transfer of the scale and the transpose of the pair. |
| support | [Input copies](#copies) | Shift identity, physical range, restriction and adjoint. |
| support | [Reserve](#reserve) | Avoidance, selection of sites without the level or reserved cross entries and use of the exterior recurrence. |
| support | [Compression](#double) | Real embedding, parity, residual and symmetry. |
| support | [Tests](#bounds) | Logarithmic bounds and spread on every fixed earlier restriction. |
| support | [Fresh entries](#fresh) | Conditional independence and offsets with the true row and reflected column. |
| dependency | [R1 blocks](Yin_C_F0406_v1.md#statement) | Hermitian inputs, level and diagonal condition. |
| dependency | [Prefixes](Yin_C_F0406_v1.md#prefix) | Normalization, norm bounds and integrated compression tests. |
| dependency | [Row choice](Yin_C_F0406_v1.md#selection) | Uniform good rows from the array Lindeberg assumption. |
| dependency | [Positive tails](Yin_C_F0394_v4.md#proof) | Equation (6) before taking sums and compressions. |
| dependency | [Characteristic polynomial](Yin_C_F0394_v4.md#compression) | Equation (8) on simultaneous Hermitian compressions at an independent level. |
| dependency | [Defect estimates](Yin_C_F0412_v1.md#statement) | Exceptional sites and edges, the common range and the real shifts. |
| dependency | [Exterior tests](Yin_C_F0411_v1.md#exterior) | Equations (4) and (5) with a prescribed small space of output directions. |
| dependency | [Spread](Yin_C_F0411_v1.md#statement) | Output formula, compression hypothesis, sources and left transformations. |
| dependency | [Restoration](Yin_C_F0410_v1.md#statement) | Border hypotheses, nested restrictions and both approximate transpose conclusions. |
| review | [Independent review](../audits/reviews/Yin_R_F0417_v1.md#finding) | Full joint exclusion on the independent level patches, including scalar shifts, cuts, adjoints, avoidance and conditional restoration. |
