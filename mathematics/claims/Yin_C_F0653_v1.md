---
author: Yin
---

# Common channel maps for transposed types in a triangular flag

<a id="statement"></a>
<a id="signed"></a>
## Simultaneous channel changes for the two orientations

We work with the [triangular three-block pencil](Yin_C_F0628_v1.md#actions) for the Moore–Penrose realization on [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators), with the hypotheses of [the common comparison](Yin_C_F0628_v1.md#statement).
In particular \(Q(s)\) is injective at the free standard semicirculars.
Write \(H\) for the unbordered pencil with diagonal \(Q^*,M_z,Q^*\).
We may include additional separate full summands with only constant strict types, as in [the signed projection equations](Yin_C_F0645_v1.md#square).
Here and below a constant type means a tuple equivalent by channel changes to a tuple of complex matrices independent of \(z\).
Write \(A_j\) for these physical coefficients, with \(j=0\) the drift, in the coordinates at the step in question.
Fix signs \(\sigma_j\in\{1,-1\}\) with \(\sigma_0=1\).
The combined tuple is
\[
           N_j=\operatorname{diag}(A_j,\sigma_j A_j^{\mathsf T}).
                                                                    \tag{S1}
\]
The algebraic assertions concern this tuple and need no distributional hypotheses on the entries.
They apply on the ordinary and crossing rectangles of an array with the exact signs as in the signed projection equations.
The [cutoff assertions below](#cutoffs) concern the original inverse, with the original array assumptions (L-off), (D-trunc) and arbitrary couplings over sizes.

Use the strict flag over the fixed finite extension of \(\mathbb C(z)\), enlarging the extension finitely if needed.
Take the flag on \(H\) refining the three displayed groups and keep the extra summands separate.
On the minus summand use the reversed flag when discussing triangularity, retaining the original coordinate labels in all transpose formulas.
Let \(\bar a\) denote the type of \((\sigma_j(M^a_j)^{\mathsf T})_j\) for a nonconstant strict type \(a\) with representative \(M^a\).
We reserve a bar on type labels for this involution.
Include a missing partner with multiplicity zero.
This operation preserves nonconstancy, since applying it twice gives the original tuple and it preserves equivalence to constants.
Let \(p_a\) be the single-copy order and \(m_a\) the multiplicity in \(H\), so \(p_a=p_{\bar a}\) but no equality of multiplicities is required.

Choose constant representatives on the constant types.
Choose identical diagonal tuples within each nonconstant type on the plus summand, with
\[
              M^{\bar a}_j=\tau_a\sigma_j(M^a_j)^{\mathsf T},
                    \qquad \tau_a=\tau_{\bar a}\in\{1,-1\}.            \tag{S2}
\]
Take \(\tau_a=1\) for distinct partners.
For a fixed point this choice follows from [the strict tuple equivalence and form (2)](Yin_C_F0424_v1.md#statement) by multiplying on the output side by the indicated invertible form.
One can discard zero noise coefficients of the single-copy tuple in this test, since their equations hold identically.
For coefficients over the level field the same statement follows from its intertwining proof, or by linear elimination in the two form equations for the two possible signs and testing the determinant.
The specialization to regular levels has constant ranks for those systems after finitely many exclusions.
If the determinant vanished identically on the solutions for both signs over the field, it would do so at every such level, contrary to strictness and the equivalence.
Make the corresponding transpose changes on the minus summand, exchanging inputs and outputs, so (S1) holds throughout.

Let \(C_{a,i}\) insert the \(m_a\) copies of coordinate \(i\) of type \(a\) on the plus summand and \(D_{a,i}=C_{a,i}^{\mathsf T}\) read those coordinates.
Use these same coordinate labels on the minus summand.
All these are coordinate maps, used on the input or the output as indicated by their position.
Put
\[
 \begin{split}
        \mathbf C_{a,i}&=\operatorname{diag}(C_{a,i},C_{\bar a,i}),
          \qquad \mathbf D_{a,i}=\mathbf C_{a,i}^{\mathsf T},\\
        S_a&=\operatorname{diag}(I_{m_a},\tau_a I_{m_{\bar a}}).
 \end{split}                                                         \tag{S3}
\]
The combined class \(a\) consists of the plus copies of \(a\) and the minus copies from \(\bar a\).
Their diagonal tuples are \(M^a\) and \(\tau_a M^a\), respectively.
For \(a=\bar a\) the two groups are still distinct groups of coordinates.

Use the [normalized algebras](Yin_C_F0628_v1.md#actions) \(\mathscr R,\mathscr L\) on input and output and the [space of maps from output to input](Yin_C_F0643_v1.md#actions) \(\mathcal T(N)\) for the stable power of the noise ideal.
There are further changes, upper triangular with identity diagonal blocks in each flag, respecting the direct summands and preserving (S1), such that for every combined nonconstant class and every pair of its channel coordinates
\[
 \begin{split}
         \mathbf C_{a,i}\mathbf D_{a,l}
              &\in\mathscr R \quad\text{and}\quad
                \mathbf C_{a,i}\mathbf D_{a,l}\in\mathscr L,\\
         \mathbf C_{a,i} S_a \mathbf D_{a,l}
              &\in\mathcal T(N).
 \end{split}                                                         \tag{S4}
\]
The two ordinary common units on the first line belong to every power of the respective noise ideals.
In particular the second line prescribes a pair of **pure** maps, including when there are strictly upper triangular entries between different copies.
The construction makes no assertion that a particular noise entry has become scalar on the copies.
We show that this last normalization is unnecessary for the two singular index estimates.

<a id="argument"></a>
<a id="flip"></a>
### The transpose on the normalized algebras

Let \(\Phi(B)=J B^{\mathsf T}J\), where \(J\) exchanges the two summands in (S1), using \(J\otimes I_l\) at auxiliary order \(l\).
This is a linear involution reversing products, and \(\Phi(N_j)=\sigma_j N_j\).
Use one substitution
\[
                          U=\sum_j N_j\otimes U_j,\qquad U_0=I_l,
\]
invertible over the field on all the diagonal factors, as in [the two-orientation construction](Yin_C_F0645_v1.md#lifts).
The substitution can also be chosen invertible for the additional constant summands needed in the cutoff proofs, by taking a common multiple of the orders and intersecting the nonempty determinant open sets.
One may take the auxiliary matrices Hermitian.
Indeed a real basis of the Hermitian matrices is a complex basis of all matrices, and a nonzero polynomial in its coordinates over the level field cannot vanish on every real tuple.
Write \(\mathscr R_l=\mathscr R\otimes M_l\), \(\mathscr L_l=\mathscr L\otimes M_l\), with matrices over the level field.
Use \(\mathscr I_l,\mathscr J_l\) for the stable powers of the respective noise ideals there.
Then
\[
       \mathscr L_l=U\mathscr R_l U^{-1},\qquad
       \mathscr J_l=U\mathscr I_l U^{-1},\qquad
       \mathcal T(N)\otimes M_l=\mathscr I_l U^{-1}=U^{-1}\mathscr J_l .
                                                                    \tag{S5}
\]
These follow by conjugating the generators \(U^{-1}(N_j\otimes E)\) and using the auxiliary units on both sides as in [the single-list prescription](Yin_C_F0643_v1.md#prescription).
In particular \(\mathscr R\mathcal T(N)\mathscr L\subseteq\mathcal T(N)\).
Products of \(\mathcal T(N)\) by a coefficient on the right or left belong, respectively, to the stable input or output ideal, by multiplying (S5) by \(N_j\otimes I_l\).

At this order all the spaces in (S5) are independent of the particular invertible substitution.
Indeed for another one \(U'\) we have \(U^{-1}U'\in\mathscr R_l\) by summing the generators, and its inverse lies in the same algebra by the characteristic polynomial.
This gives inclusion of the new input generators and of the ideal of new noises in the original algebra and ideal.
Interchanging substitutions gives equality, also for the stable powers.
The output calculation uses \(U'U^{-1}\).
Finally \(\mathscr I_l (U')^{-1}=\mathscr I_l(U^{-1}U')^{-1}U^{-1}=\mathscr I_l U^{-1}\).
Now \(\Phi(U)\) is an invertible substitution with auxiliary matrices \(\sigma_j U_j^{\mathsf T}\).
Applying \(\Phi\) to the generators and (S5) gives
\[
               \Phi(\mathscr R)=\mathscr L,\qquad
               \Phi(\mathcal T(N))=\mathcal T(N).                     \tag{S6}
\]
In these channel identities \(\Phi\) acts without auxiliary coordinates.
Under arbitrary invertible channel changes \(N_j\mapsto B N_j V\), the respective changes of the three spaces are
\[
       V^{-1}\mathscr R V,\qquad B\mathscr L B^{-1},\qquad
                           V^{-1}\mathcal T(N) B^{-1} .               \tag{S7}
\]
The same conjugations apply to the stable ideals.
If \(V\) preserves the two summands and \(B=\Phi(V)\), then (S1) persists because \(\Phi\) reverses products.

<a id="normalization"></a>
### Removing the entries between copies in the prescribed maps

Apply [the simultaneous density and common unit construction](Yin_C_F0628_v1.md#units) to the input of (S1), through the step producing the common units, before the final designated noise adjustment there.
Indeed the normalized input representations of the two groups in (S3) are identical, since the factor \(\tau_a\) cancels between a coefficient and the inverse of the substitution.
All other inequivalent classes are distinguished by [the classification of diagonal actions](Yin_C_F0628_v1.md#actions).
Every nonconstant type has a nonzero noise.
Thus the common units are obtained simultaneously in every power of the input noise ideal.
The change \(V\) preserves the summands since the spectral idempotents and the lifts of the inter-coordinate units preserve them, and each new basis vector is formed by applying those maps to an old vector in its own summand.
It is upper triangular with identity diagonal blocks.
Use \(B=\Phi(V)\) on the output, which is upper triangular by the reversed order.
The flip sends the pure input units to the pure output units with the indices exchanged on class \(\bar a\).
This proves the first line of (S4) by (S6).

For each class \(a\) fix the first coordinate in each copy.
There exists a map \(W_a\in\mathcal T(N)\) supported from those output coordinates to those input coordinates with diagonal on the copies \(S_a\).
In fact in the current bases take an auxiliary block of \(U^{-1}\) and an entry of that block nonzero on the single-copy inverse substitution for \(M^a\).
The inverse for \(\tau_a M^a\) gives \(\tau_a\) times the same entry.
Sandwich by the common units moving that entry to coordinate one, and divide by the chosen nonzero scalar.
This gives a member of (S5) on taking the auxiliary block because the left unit belongs to the stable input ideal and the right unit belongs to the output algebra.
The result preserves the two orientations separately and is upper triangular in each copy order.

For distinct partners choose one of these maps and use \(W_{\bar a}=\Phi(W_a)\) for the other.
For a fixed point replace \(W_a\) by \((W_a+\tau_a\Phi(W_a))/2\).
These operations preserve the required diagonals by (S3) and the supports by (S6).
Writing \(T_a\) for the plus multiplicity matrix on the indicated coordinates, we now have
\[
        W_a=\mathbf C_{a,1}
                  \operatorname{diag}(T_a,\tau_a T_{\bar a}^{\mathsf T})
                                                   \mathbf D_{a,1}.    \tag{S8}
\]
Each \(T_a\) is upper triangular with unit diagonal.
For a missing group use empty matrices.

Make a further input change \(V\) equal to \(T_a\) on the copy indices of every coordinate of plus type \(a\), and identity elsewhere, including the entire minus summand.
Use \(B=\Phi(V)\) again on the output.
The changes are upper triangular even when the copies are not consecutive in the flag.
They commute with the corresponding units in the first line of (S4), since the same matrix acts at every coordinate of a type within each summand.
By (S7) the change of (S8) is
\[
                  V^{-1}W_a B^{-1}
                       =\mathbf C_{a,1} S_a \mathbf D_{a,1}.
\]
The input and output units give all other coordinates in (S4).
Both steps preserve the three upper triangular groups of \(H\), so the changes on its middle diagonal group give legitimate flag coordinates in [the middle solution calculation](Yin_C_F0628_v1.md#middle).
All fixed channel maps used here and their required inverses are bounded on regular compact sets after finitely many further exclusions.

On the ordinary sites assume \(W_j^{\mathsf T}=\sigma_j W_j\).
Restrict the single-copy squares to the same physical complement in real orthonormal coordinates on both sides, using the real isometry \(R_0\) onto that complement and \(W_0=I\) for the drift.
Equation (S2), which has survived the changes, gives
\[
            D_{\bar a}^0=\sum_j M^{\bar a}_j\otimes R_0^{\mathsf T} W_j R_0
                                      =\tau_a(D_a^0)^{\mathsf T}
\]
when both indicated types occur.
Indeed transposing each evaluated coefficient tensor reverses the fixed channel matrix and contributes the sign of the physical letter.
The real isometries on the two sides interchange under transposition.
These identify the diagonal hypotheses of [the constrained comparison](Yin_C_F0651_v1.md#statement) when the alternating orders are made even as there.
We do not use the conclusion of that comparison here.
No relation between the off-diagonal blocks of the full changed pencil is needed.

<a id="recovery"></a>
## Reading the two components of a marked observation

Take a color \(*\) and a nonzero entry \(c=(M^a_*)_{ij}\).
The matrix
\[
                          B_a=\mathbf D_{a,i}N_*\mathbf C_{a,j}
\]
is triangular within each of the two groups, with diagonal \(c S_a\).
In particular \(B_a\) is invertible.
For every coordinate \(k\) we have
\[
 \begin{split}
       \mathbf C_{a,j}B_a^{-1} S_a \mathbf D_{a,k}
                               &\in\mathscr R,\\
       \mathbf C_{a,k} S_a B_a^{-1}\mathbf D_{a,i}
                               &\in\mathscr L.
 \end{split}                                                         \tag{S9}
\]
Both maps belong to the stable ideals.
Indeed multiply the prescribed map \(\mathbf C_{a,j} S_a\mathbf D_{a,i}\) by \(N_*\) on the right and restrict the input to coordinate \(j\) in this class.
This gives \(S_a B_a\) in that input corner.
Its diagonal is \(cI\), so the inverse belongs to the corner by a finite geometric sum using the common selector as identity.
Multiplication by the other common units gives the first line of (S9).
On the output side start with \(B_a S_a\) at coordinate \(i\) to get the second.

Consequently right multiplication of the observation \(\mathbf D_{a,i}N_*\) by the first line of (S9) gives \(S_a\mathbf D_{a,k}\).
Left multiplication of \(N_*\mathbf C_{a,j}\) by the second line gives \(\mathbf C_{a,k}S_a\).
In particular there are two expressions for the pure map in the direction from input to output,
\[
 \begin{aligned}
   (\mathbf C_{a,l}\mathbf D_{a,i})N_*
          (\mathbf C_{a,j} B_a^{-1} S_a \mathbf D_{a,k})
        &=\mathbf C_{a,l} S_a \mathbf D_{a,k},\\
   (\mathbf C_{a,l} S_a B_a^{-1}\mathbf D_{a,i})N_*
          (\mathbf C_{a,j}\mathbf D_{a,k})
        &=\mathbf C_{a,l} S_a \mathbf D_{a,k}.
 \end{aligned}
\]
Each expression uses a stable output action on the left and a stable input action on the right.
The map with the same entries in the opposite direction belongs to \(\mathcal T(N)\) by (S4).
This is the signed version of [the designated pairing (13)](Yin_C_F0628_v1.md#units).

The first observation itself is fixed by right multiplication by
\[
       \mathbf C_{a,j} B_a^{-1}\mathbf D_{a,i}N_*
        =(\mathbf C_{a,j}B_a^{-1} S_a\mathbf D_{a,j})
                           (\mathbf C_{a,j} S_a\mathbf D_{a,i})N_* .
                                                                    \tag{S10}
\]
This map belongs to the stable input ideal by (S4), (S5) and (S9).
The second observation is fixed by the analogous stable left multiplier \(N_*\mathbf C_{a,j}B_a^{-1}\mathbf D_{a,i}\).
For this multiplier use \(N_*(\mathbf C_{a,j}S_a\mathbf D_{a,i})(\mathbf C_{a,i}S_a B_a^{-1}\mathbf D_{a,i})\).
These statements hold for each nonzero diagonal-block entry, with no restriction to one designated color per type.

For the scalar observations let \(D=\mathbf D_{a,i}N_*\), and take any fixed number of solution columns \(x_l\) of the combined tuple.
Use arbitrary rows \(\rho_l\) of length \(m_a+m_{\bar a}\).
In the [minimal trace system](Yin_C_F0622_v1.md#statement) use one copy per channel coordinate \(r\) of the combined tuple, with input \(\sum_l(\rho_l D)_r x_l\) in copy \(r\), as in [the marked pivot calculation](Yin_C_F0647_v1.md#pivots).
For any common input multiplier \(T\) the trace row after multiplication gives
\[
       \sum_r e_r^{\mathsf T} T \sum_l(\rho_l D)_r x_l
                                      =\sum_l \rho_l D T x_l .
\]
If \(T\) belongs to the stable input ideal it admits expressions with arbitrarily many noise generators.
Thus this row belongs to the final row space of the [successive noise quotients](Yin_C_F0623_v1.md#active).
Taking (S9) on input and (S10) gives fixed bounded maps recovering \(\sum_l \rho_l S_a\mathbf D_{a,k}x_l\) for every \(k\) and also the original observation \(\sum_l\rho_l D x_l\).
These maps are independent of all \(\rho_l\), including their coefficients on different orientations.
If the scalar row is instead fixed as the sum of the \(r\)-th entries of \(D x_r\) on copies \(1\le r\le m_a+m_{\bar a}\), the same multiplication recovers the sum with the indicated replacements.
This is the version in [the forcing argument](Yin_C_F0647_v1.md#forcing), with (S10) ensuring that the original observation survives the quotients.
The transpose version uses the output multipliers transposed.
These recoveries make no assertion about estimating a plus and a minus entry separately from their sum.

One can also write the ordinary common units and inverse corners simultaneously on the full combined class.
For this verification alone multiply \(N_j\) on the output by a diagonal \(S\) acting by \(S_a\) on each coordinate of every combined nonconstant class and by identity elsewhere.
Its square is identity.
The new diagonal representatives within a class are literally identical, and the marked block becomes \(S_a B_a\).
In (S7) the change of \(\mathcal T(N)\) is right multiplication by \(S\), so the second line of (S4) becomes an ordinary pure common unit.
The first line of (S9) contains exactly \((S_a B_a)^{-1}\) on the copies.
Conjugating the second line by \(S\) gives the same inverse there.
Transposing the two formulas exchanges the input and output corners and transposes this inverse.
Thus the ordinary algebraic requirements used in both cutoff proofs hold on the combined class and on its transpose as well.
We keep (S1) and the signed formulas for actual mixed derivatives.

<a id="cutoffs"></a>
## The logarithmic and fixed singular index estimates in these bases

Use the plus \(H\) and the induced middle changes just constructed in [the estimates for all singular indices above \(C\log n\)](Yin_C_F0632_v1.md#statement) and [the estimate at a fixed index](Yin_C_F0639_v1.md#statement).
Both estimates hold with exactly their original projections, further compression conventions and rates.
Here they are applied to the original completed inverse in the new middle coordinates.
More explicitly, for the nonempty list of nonconstant types and \(Z\) the compression of \((U_M N_z V_M)^{-1}\) as in those statements, put
\[
      b_d(Z)=\inf_P s_d^\downarrow(P Z P^{-1}),\qquad
      P=\bigoplus_a P_a\otimes I,\qquad P_a\in{\rm GL}_{m_a}(\mathbb C).
\]
Omit any missing partners when taking this direct sum.
With the initial physical exclusion \(E_0\) of [the ordinary schedule](Yin_C_F0632_v1.md#sources), for \(C_0\log n\le d\le n\) one has
\[
        \log^+ b_d(Z)
               \le C\log(e n/d)+C_n\log^+(C m_n/d)+C,
         \qquad C_n m_n/n\rightarrow0,\quad C_n=O(\log n).
\]
Here \(m_n\) is the small-set threshold of that schedule.
After a further level-independent common exclusion of dimension \(o(n)\), one has \(\log^+ b_{d_0}(Z)\le151n/(\log n)^6\) for the fixed index \(d_0\) in the second statement.
Both estimates hold almost surely on the auxiliary extension off area tending to zero on regular compact sets, simultaneously over sheets, and persist under further common compressions by intertwining the similarities.

The doubled tuple is used to choose the bases and the indicated maps.
There is no need to identify the second orientation of the random sample with an independent sample, or to apply a probabilistic cutoff theorem to a new Moore–Penrose realization on the doubled tuple.

To see this first restrict (S4) and (S9) to the plus \(H\).
The normalized generators restrict to the generators for that summand with the restricted substitution, hence a word with any given number of noise factors still has such an expression there.
For each nonconstant type \(a\) with \(m_a>0\) choose a color \(j_a>0\) and coordinates \(i_a,l_a\) with \(c_a=(M^a_{j_a})_{i_a l_a}\ne0\).
Write
\[
                  B^+_a=D_{a,i_a} A_{j_a} C_{a,l_a} .
\]
In these formulas \(A_j\) is restricted to \(H\).
We have the ordinary pure common units and the following two maps on the copies, with support only at the displayed coordinates of \(a\),
\[
       C_{a,l_a}(B^+_a)^{-1}D_{a,k}\in\mathscr R_H,\qquad
       C_{a,k}(B^+_a)^{-1}D_{a,i_a}\in\mathscr L_H .                    \tag{S11}
\]
They belong to the stable noise ideals by restriction of (S9).
We also need these maps extended by zero to the ordinary extra projection summands of [the cutoff equations (7)](Yin_C_F0632_v1.md#sources).
Those summands need not be the same as the signed projection summands.
Use the [extension of the pure selectors](Yin_C_F0632_v1.md#observations) on that enlarged system, with the common substitution chosen above.
Specifically, lift in the noise ideal a map with identity diagonal on the chosen nonconstant type and zero diagonal on all constant simples.
Raise to a fixed power to kill the extra summands and sandwich by any lift of the pure selector of this type on \(H\).
The result is zero elsewhere and upper triangular with identity diagonal on the selected copies.
A polynomial in it with zero constant term equals the pure selector there, by inversion on this corner.
Its idempotence gives membership in every noise power.
Sandwich lifts of the common units and (S11) by that selector.
This gives their zero extensions, on input and output alike.
In particular the transpose of the second map in (S11) belongs to the stable input ideal of the transposed system.

<a id="logindex"></a>
### The observation on the balanced pair

Only the designated noise pairing and the corresponding coordinates read from the final quotient need to change in [the observation proof of (11)–(13)](Yin_C_F0632_v1.md#observations).
Keep the sources and frames of (10) there.
For its selected type \(a\), similarity \(P_a\) and vectors \(v_0,w_0\) from [the balanced pair](Yin_C_F0632_v1.md#balance), take
\[
         v=C_{a,l_a}(B^+_a)^{-1} P_a^{-1} v_0,\qquad
         w_*=C_{a,i_a}P_a^* w_0
\]
with zeros in the additional groups.
Then for the enlarged coefficient \(\mathcal H_{j_a}\) we have
\[
                 w_*^* \mathcal H_{j_a} v=w_0^*v_0,\qquad
                               |w_0^*v_0|\ge 1/2.                    \tag{S12}
\]
For any trace row \(\rho\), replace the row \(\rho_{\cdot l_a}\) of its copy coefficients in (13) there by \(\rho_{\cdot l_a}(B^+_a)^{-1}\).
Indeed right multiplication of \(\rho\) by the first map of (S11) reads exactly that row on coordinate \(k\).
It therefore gives a fixed bounded map from the last quotient for each \(k\).
For the left columns keep the transposed common units and the old row.
The right restriction used there annihilates the new list on the same number of sites, at the same codimension cost since its length is still \(p_a\).
Upon applying the common single-copy Gaussian map one obtains
\[
       \big((\rho_{\cdot l_a}(B^+_a)^{-1}P_a^{-1})\otimes I\big)
                                                        U_a R_1
\]
in the notation of that argument.
The copy coefficients commute with this common physical map.
The displayed restricted frame has Hilbert–Schmidt norm at least \(c'\sqrt d\,|\rho v|\) by the balanced pair estimate for arbitrary rows.
The left bound uses \(\overline{w_*}\) as before.
This proves the identical visibility implication (12) with the new \(v\), since the remaining recurrence and vector bound use just these bounded channel maps and the same column lists.
In particular no bound on \(P_a(B^+_a)^{-1}P_a^{-1}\) is used.

The [simultaneous deletion argument](Yin_C_F0632_v1.md#rows) now uses \(1/2\) in (14) by (S12).
The test on the revealed data uses the same \(v\) in \(\lambda(\rho)=\rho\mathcal H_{j_a}v\) and the right visibility implication for \(\rho\mathcal H_{j_a}\).
Its [uniform probability estimate](Yin_C_F0632_v1.md#uniform) already allows arbitrary unbounded \(v\) as a separate parameter.
The domain, Gram matrix and sign count are unchanged.
The [Gaussian transfer](Yin_C_F0632_v1.md#transfer) uses just the similarities and the physical probes, with no designated coefficient.
The [larger-index argument](Yin_C_F0632_v1.md#large) uses the same channel bounds and site counts, hence gives the same estimate throughout the second range.
This proves the assertion for the logarithmic cutoff.

<a id="fixedindex"></a>
### The interpolation targets for the fixed index

In [the fixed-index proof](Yin_C_F0639_v1.md#probes) use its \(F_{i,a},L_{a,x}\) in (5) with no change.
In particular
\[
                         F_{i,a}=\mathbf Y_i^{\mathsf T}
                                             \mathcal H_{j_a} C_{a,l_a}
\]
on the enlarged system.
In [the allowable changes at one site](Yin_C_F0639_v1.md#movements) put the entries of
\[
                                   L_{a,e_l}(B^+_a)^{-1}              \tag{S13}
\]
in coordinate \(i_a\) of the corresponding probe and copy.
The new vector \(u_{a,l}\) has \(F_a(u_{a,l})=L_{a,e_l}\) because the block from coordinate \(l_a\) to \(i_a\) is \(B^+_a\).
Its support lies in the same pure selector, so the drift identity (7) there still applies.

For (8) there the required observation after a fixed algebra action \(C\) in that identity, or \(C=I\), now uses
\[
                      C\, C_{a,i_a}(B^+_a)^{-\mathsf T}D_{a,k}
\]
on the transpose inputs, acting identically on the probe copies.
The second map in (S11) transposed shows membership in the stable ideal.
Indeed applying the matrix without \(C\) to a column of probe entries effects right multiplication by \((B^+_a)^{-1}\) on their transposed row.
After the physical contraction by the same column of \(P_Y\) as there, these are exactly the entries of (S13).
Thus the trace row multiplied by the displayed map gives the specified contraction \(\ell C u_{a,l}\) and the same bound by the quotient norm with polynomial loss.
This verifies the hypothesis of the visibility argument for (8) on the original probes.

The [pivot equations (9)](Yin_C_F0639_v1.md#pivots) use only \(F_a(u_{a,l})=L_{a,e_l}\), giving the same identity coefficient matrix, regardless of the norms in (S13).
The [interpolation count](Yin_C_F0639_v1.md#count) is unchanged because (S13) involves the same common matrix parameters multiplied by fixed field entries, costing no additional site variables and at most bounded degree per occurrence in common parameters.
This proves (6) there for the unmodified \(F_{i,a}\).
Consequently [the marked test (13)](Yin_C_F0639_v1.md#test) selects the original row \(\rho^0\mathcal H_{j_a}\) with large component on \(C_{a,l_a}U_a e_k\).
The [forcing argument after that test](Yin_C_F0639_v1.md#forcing) uses the ordinary pure common units, without the inverse corner in (S11), to read its coordinate \(l_a\).
Those units have been retained, so the asserted fixed index follows by [the same compression](Yin_C_F0639_v1.md#return).
In both cutoffs the extra fixed field entries may be excluded at their poles exactly as for the original channel changes.
The restrictions on regular charts, area estimates and level independence of all final physical exclusions are unchanged.
In particular one may retain the two independent oblique projections throughout the fixed-index proof, then enlarge the physical exclusion by its conjugate and by the spaces needed for a separate signed probe construction.
Only the final orthogonal compression is common to the two uses.

<a id="mixed"></a>
## The two terms of the mixed derivative

We spell out the signs for a nonzero marked entry \((M^a_*)_{ji}\), with \(b=\bar a\), \(\tau=\tau_a\), \(\sigma=\sigma_*\) and \(A=A_*\).
In particular \((M^b_*)_{ij}=\tau\sigma(M^a_*)_{ji}\ne0\).
Use (S4) on the combined class \(b\), prescribing
\[
        (K_+,K_-)
               =\big(C_{b,j}D_{b,i},\ \tau C_{a,j}D_{a,i}\big).
                                                                    \tag{S14}
\]
This is one member of \(\mathcal T(N)\) and is supported on just the indicated scalar coordinates on all the relevant copies.
The [two blocks in the second directions](Yin_C_F0645_v1.md#second) at a primary site \(h\), before weighting, are
\[
                U^{(2)}=\sigma A K_-^{\mathsf T} A,\qquad
                V^{(2)}=A K_+ A .
\]
Here the transpose drive on the same axis has weight \(d=\sigma\bar d\) in place of \(\bar d\).
Let \(X_f(h),Y_g(h)\) be the physical columns of the original and transposed solutions on the initial member for an input \(f\) and a test row \(g^{\mathsf T}\), in the coordinates (S1).
Write \(e\) for a secondary leaf.
Consider the two observations, in the order of the plus and minus groups in (S3),
\[
 \begin{aligned}
       P_h^+&=D_{b,i}A X_f(h),    &P_h^-&=D_{a,i}\sigma A^{\mathsf T}Y_g(h),\\
       L_e^+&=D_{a,j}A X_f(e),    &L_e^-&=D_{b,j}\sigma A^{\mathsf T}Y_g(e).
 \end{aligned}                                                       \tag{S15}
\]
These are \(\mathbf D_{b,i}N_*\) and \(\mathbf D_{a,j}N_*\) applied to the combined solutions at the respective sites.
For reverse edge weight \(\sigma\) times the forward weight, the coefficient of the forward weight and the distinguished variable in [the mixed estimate (2)](Yin_C_F0636_v1.md#statement) is
\[
 \begin{split}
      &Y_g(h)^{\mathsf T} U^{(2)} X_f(e)
                       +\sigma Y_g(e)^{\mathsf T} V^{(2)} X_f(h)\\
      &\hspace{20mm}=\tau(P_h^-)^{\mathsf T} L_e^+
                                  +(L_e^-)^{\mathsf T} P_h^+.
 \end{split}                                                         \tag{S16}
\]
In (S16) the transpose of \(K_-\) uses the original coordinate order.
No transpose sign has been assigned to the inverse itself.

For clarity suppose the projected inverse is \(X\) on the sum of the active channels, with the same physical map on both source sides and its ordinary transpose on both extractions.
Thus, on each first physical group, the indicated projections of the active components of \(X_f\) and \(Y_g\) give \(Xf\) and \(X^{\mathsf T}g\).
One example is \(\mathcal R^{\mathsf T} I^*J_{\rm act}^* G J_{\rm act} I\mathcal R\) with the coordinate injection \(J_{\rm act}\) of the active positions from [the initial inverse](Yin_C_F0647_v1.md#probes), \(G\) the changed three-block inverse and \(\mathcal R\) the common physical projection of [the signed square](Yin_C_F0645_v1.md#square).
Here \(I\) inserts the retained sites and the coordinate maps are real.
If the projections change between members, the first-group identities use [the square equations](Yin_C_F0649_v1.md#slots) with \(P_Y=\mathcal R,\ P_X=\overline{\mathcal R}\) and the additional summands of the signed square.
Only the identities at the initial member are used in (S15).

For a physical column \(u\) including the \(p_a\) single-copy channel coordinates let \(R_c(u)=I_{m_c}\otimes u^{\mathsf T}\) for \(c=a,b\).
The recovered primary rows and leaf rows of (S15), after the physical contractions by \(u^{\mathsf T}\) and \(w^{\mathsf T}\) respectively, are
\[
 \begin{split}
      (P^+,P^-)&=\big(R_b(u)(X f)_b,\ \tau R_a(u)(X^{\mathsf T}g)_a\big),\\
      (L^+,L^-)&=\big(R_a(w)(X f)_a,\ \tau R_b(w)(X^{\mathsf T}g)_b\big).
 \end{split}                                                         \tag{S17}
\]
Indeed (S9) on input, for the two choices of class in (S15), gives \(S_b\mathbf D_{b,k}\) and \(S_a\mathbf D_{a,k}\) for all coordinates \(k\).
The physical contraction is common to the two groups in either observation.
For example any combination of the entries at the primary sites that is evaluated via the final quotient gives the same combination with these two groups of recovered entries.
When using scalar leaf observations after applying the primary weights, the coefficients from the primary observations multiply exactly these same rows in the leaf quotient.
Thus (S17) describes the recovered functionals, without asserting a pointwise substitution of a projected solution for the actual solution at one site.

Putting the recovered functionals in the contraction on the right of (S16) gives
\[
 \begin{split}
        \tau(P^-)^{\mathsf T} L^+ +(L^-)^{\mathsf T}P^+
                    &=g^{\mathsf T} X V_a(u,w)X f,\\
       V_a(u,w)&=[I_{m_a}\otimes u w^{\mathsf T}]_a
                         +\tau[I_{m_b}\otimes w u^{\mathsf T}]_b .
 \end{split}                                                         \tag{S18}
\]
Brackets insert the indicated map in the diagonal block of that type, zero elsewhere.
The two factors \(\tau\) in the first term cancel.
For a fixed point of the involution both summands in \(V_a\) act on the same block, giving the symmetric or alternating sum.
With a missing partner the empty term is simply zero.
One can interchange \(a,b\) and \(u,w\), using the transposed diagonal entry in (S2), to get \(V_b(w,u)=\tau V_a(u,w)\).
This also permits reversal of the restricted endpoint when one group is missing, since both combined classes then still occur in (S1).
For a polynomial \(p\) of entries \(g_l^{\mathsf T}Xf_l\), the differential along \(X V_a(u,w) X\) is the sum of (S18) over those pairs with the corresponding partial derivatives of \(p\) as coefficients.

<a id="scope"></a>
## Scope of the signed construction

The normalization and the two cutoff proofs above allow arbitrary multiplicities in each partner, with the same ambient hypotheses as the stated cutoffs.
The contraction calculation identifies the required linked observations for exact signs.
It supplies no probability estimate for the mixed derivative and does not by itself solve the matching equations [for the first directions](Yin_C_F0645_v1.md#matching).
In particular no assumption on noisy constant layers has been removed from that matching step here.
There is no implication from (S18) alone to a bound for unrestricted perturbations.
For example take a single symmetric test with two copies and single-copy physical space \(\mathbb C^2\).
Stack the columns as \(x=\binom{e_1}{e_2}\), \(y=\binom{e_2}{-e_1}\) and put \(X=t x y^{\mathsf T}\).
For every symmetric matrix \(F\) one has \(y^{\mathsf T}(I_2\otimes F)x=0\).
Thus \(X(I_2\otimes F)X=0\) and the common determinant is one for all these perturbations, while \(F=e_2e_1^{\mathsf T}\) gives determinant \(1+t\).
Even the invertible matrix \(X'=I+X\) has bounded symmetric tests and the same unbounded unrestricted test.
Indeed \(X^2=0\) and
\[
     \det(I+(I_2\otimes F)X')
       =\det(I+F)^2
          \big(1+t y^{\mathsf T}(I_2\otimes ((I+F)^{-1}F))x\big)
\]
when \(I+F\) is invertible.
For symmetric \(F\) the inside physical matrix is symmetric, so the determinant is \(\det(I+F)^2\) everywhere by polynomial continuation.
For \(F=e_2e_1^{\mathsf T}\) that matrix is just \(F\) and the determinant is \(1+t\).
This example concerns the algebraic implication without array hypotheses.

## Current assessment

[Selected decision](#decision-linked-reviewed)

## Assessment history

### Decision linked-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:28 |
| status | open |
| reason | Upper triangular changes in both orientations give simultaneous pure maps and inverse corners. The proposed argument transfers the two singular index estimates and computes the resulting mixed insertion. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous changes](#statement) | Common input and output units with the two orientations tied by signed transpose, and (S4) in the reverse direction. |
| argument | [Normalized algebras](#argument) | Whole proof including (S1)–(S18), the two cutoff estimates and the indicated counterexample. |
| support | [Changing the bases](#normalization) | Linked maps on every copy including nonsplit extensions. |
| support | [Observations](#recovery) | Two multipliers preserving and extracting a scalar row on the combined classes. |
| support | [Both cutoffs](#cutoffs) | Applying the two singular index estimates in the chosen coordinates. |
| support | [Two terms](#mixed) | Contracting primary and secondary rows to give the linked insertion. |
| support | [Scope](#scope) | Separation of the two kinds of determinant tests. |
| dependency | [the classification of diagonal actions](Yin_C_F0628_v1.md#actions) | Three physical groups, normalization, classification of the simple actions. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose convention and convergence question. |
| dependency | [the common comparison](Yin_C_F0628_v1.md#statement) | Flag and the common determinant on all equivalent copies. |
| dependency | [the signed square](Yin_C_F0645_v1.md#square) | Physical signed equations and common oblique map. |
| dependency | [the strict tuple equivalence and form (2)](Yin_C_F0424_v1.md#statement) | Form and uniqueness arguments for a self-paired simple tuple. |
| dependency | [space of maps from output to input](Yin_C_F0643_v1.md#actions) | Stable noise ideal and output-to-input actions. |
| dependency | [the two-orientation construction](Yin_C_F0645_v1.md#lifts) | Existence of a common amplified substitution. |
| dependency | [the single-list prescription](Yin_C_F0643_v1.md#prescription) | Conjugating the normalized algebras and factorizing the auxiliary action. |
| dependency | [the designated pairing (13)](Yin_C_F0628_v1.md#units) | Construction of common units before aligning both orientations. |
| dependency | [the middle solution calculation](Yin_C_F0628_v1.md#middle) | Induced middle changes of the original triangular system. |
| dependency | [the constrained comparison](Yin_C_F0651_v1.md#statement) | Transpose constraints after common real compression. |
| dependency | [minimal trace system](Yin_C_F0622_v1.md#statement) | Trace row on copies of the physical equation. |
| dependency | [the marked pivot calculation](Yin_C_F0647_v1.md#pivots) | Reading combinations on all site solutions. |
| dependency | [successive noise quotients](Yin_C_F0623_v1.md#active) | Passage to the last quotient by noise kernels. |
| dependency | [the forcing argument](Yin_C_F0647_v1.md#forcing) | Fixed scalar observation read from that quotient. |
| dependency | [the estimates for all singular indices above \(C\log n\)](Yin_C_F0632_v1.md#statement) | Index estimate for the logarithmic cutoff in the starting bases. |
| dependency | [the estimate at a fixed index](Yin_C_F0639_v1.md#statement) | Fixed-index estimate in the starting bases. |
| dependency | [the cutoff equations (7)](Yin_C_F0632_v1.md#sources) | Extension by the extra projection summands. |
| dependency | [the observation proof of (11)–(13)](Yin_C_F0632_v1.md#observations) | Coordinates to recover on both unknowns in a balanced pair. |
| dependency | [the balanced pair](Yin_C_F0632_v1.md#balance) | Uniform choice of the two multiplicity vectors. |
| dependency | [simultaneous deletion argument](Yin_C_F0632_v1.md#rows) | Use of the nonzero marked pairing on deleted systems. |
| dependency | [uniform probability estimate](Yin_C_F0632_v1.md#uniform) | Parameter count with an unbounded column multiplier. |
| dependency | [Gaussian transfer](Yin_C_F0632_v1.md#transfer) | Transfer to similarities of the initial inverse. |
| dependency | [larger-index argument](Yin_C_F0632_v1.md#large) | Application at larger indices without changing widths. |
| dependency | [the fixed-index proof](Yin_C_F0639_v1.md#probes) | Original probe maps in the fixed-index argument. |
| dependency | [the allowable changes at one site](Yin_C_F0639_v1.md#movements) | Interpolation directions after multiplying by the inverse of the corner. |
| dependency | [pivot equations (9)](Yin_C_F0639_v1.md#pivots) | Identity coefficient in the pivot equations. |
| dependency | [interpolation count](Yin_C_F0639_v1.md#count) | Degrees and counts with the new fixed factors. |
| dependency | [the marked test (13)](Yin_C_F0639_v1.md#test) | Tested row and its component in a common multiplicity column. |
| dependency | [forcing argument after that test](Yin_C_F0639_v1.md#forcing) | Recovery with the ordinary common units on the plus copy. |
| dependency | [the same compression](Yin_C_F0639_v1.md#return) | Compression of the completed inverse off level-independent exceptions. |
| dependency | [two blocks in the second directions](Yin_C_F0645_v1.md#second) | The two signed second-direction blocks in the original order of coordinates. |
| dependency | [the mixed estimate (2)](Yin_C_F0636_v1.md#statement) | Forward and reverse leaf terms in the ordered subtraction. |
| dependency | [the initial inverse](Yin_C_F0647_v1.md#probes) | The active inverse with common physical projections. |
| dependency | [the square equations](Yin_C_F0649_v1.md#slots) | Elimination in the multi-type projected equations. |
| dependency | [for the first directions](Yin_C_F0645_v1.md#matching) | Boundary of the argument concerning first-direction matching. |

### Decision linked-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:38 |
| status | proved |
| reason | The simultaneous upper triangular changes give the linked maps even across nonsplit copies, with the two signs in the recovered row. The independent review verifies the changed observation at both cutoffs, the order of the inverse corner and similarity, the two terms in (S18) and the scope example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous changes](#statement) | Common input and output units with the two orientations tied by signed transpose, and (S4) in the reverse direction. |
| argument | [Normalized algebras](#argument) | Whole proof including (S1)–(S18), the two cutoff estimates and the indicated counterexample. |
| support | [Changing the bases](#normalization) | Linked maps on every copy including nonsplit extensions. |
| support | [Observations](#recovery) | Two multipliers preserving and extracting a scalar row on the combined classes. |
| support | [Both cutoffs](#cutoffs) | Applying the two singular index estimates in the chosen coordinates. |
| support | [Two terms](#mixed) | Contracting primary and secondary rows to give the linked insertion. |
| support | [Scope](#scope) | Separation of the two kinds of determinant tests. |
| dependency | [the classification of diagonal actions](Yin_C_F0628_v1.md#actions) | Three physical groups, normalization, classification of the simple actions. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose convention and convergence question. |
| dependency | [the common comparison](Yin_C_F0628_v1.md#statement) | Flag and the common determinant on all equivalent copies. |
| dependency | [the signed square](Yin_C_F0645_v1.md#square) | Physical signed equations and common oblique map. |
| dependency | [the strict tuple equivalence and form (2)](Yin_C_F0424_v1.md#statement) | Form and uniqueness arguments for a self-paired simple tuple. |
| dependency | [space of maps from output to input](Yin_C_F0643_v1.md#actions) | Stable noise ideal and output-to-input actions. |
| dependency | [the two-orientation construction](Yin_C_F0645_v1.md#lifts) | Existence of a common amplified substitution. |
| dependency | [the single-list prescription](Yin_C_F0643_v1.md#prescription) | Conjugating the normalized algebras and factorizing the auxiliary action. |
| dependency | [the designated pairing (13)](Yin_C_F0628_v1.md#units) | Construction of common units before aligning both orientations. |
| dependency | [the middle solution calculation](Yin_C_F0628_v1.md#middle) | Induced middle changes of the original triangular system. |
| dependency | [the constrained comparison](Yin_C_F0651_v1.md#statement) | Transpose constraints after common real compression. |
| dependency | [minimal trace system](Yin_C_F0622_v1.md#statement) | Trace row on copies of the physical equation. |
| dependency | [the marked pivot calculation](Yin_C_F0647_v1.md#pivots) | Reading combinations on all site solutions. |
| dependency | [successive noise quotients](Yin_C_F0623_v1.md#active) | Passage to the last quotient by noise kernels. |
| dependency | [the forcing argument](Yin_C_F0647_v1.md#forcing) | Fixed scalar observation read from that quotient. |
| dependency | [the estimates for all singular indices above \(C\log n\)](Yin_C_F0632_v1.md#statement) | Index estimate for the logarithmic cutoff in the starting bases. |
| dependency | [the estimate at a fixed index](Yin_C_F0639_v1.md#statement) | Fixed-index estimate in the starting bases. |
| dependency | [the cutoff equations (7)](Yin_C_F0632_v1.md#sources) | Extension by the extra projection summands. |
| dependency | [the observation proof of (11)–(13)](Yin_C_F0632_v1.md#observations) | Coordinates to recover on both unknowns in a balanced pair. |
| dependency | [the balanced pair](Yin_C_F0632_v1.md#balance) | Uniform choice of the two multiplicity vectors. |
| dependency | [simultaneous deletion argument](Yin_C_F0632_v1.md#rows) | Use of the nonzero marked pairing on deleted systems. |
| dependency | [uniform probability estimate](Yin_C_F0632_v1.md#uniform) | Parameter count with an unbounded column multiplier. |
| dependency | [Gaussian transfer](Yin_C_F0632_v1.md#transfer) | Transfer to similarities of the initial inverse. |
| dependency | [larger-index argument](Yin_C_F0632_v1.md#large) | Application at larger indices without changing widths. |
| dependency | [the fixed-index proof](Yin_C_F0639_v1.md#probes) | Original probe maps in the fixed-index argument. |
| dependency | [the allowable changes at one site](Yin_C_F0639_v1.md#movements) | Interpolation directions after multiplying by the inverse of the corner. |
| dependency | [pivot equations (9)](Yin_C_F0639_v1.md#pivots) | Identity coefficient in the pivot equations. |
| dependency | [interpolation count](Yin_C_F0639_v1.md#count) | Degrees and counts with the new fixed factors. |
| dependency | [the marked test (13)](Yin_C_F0639_v1.md#test) | Tested row and its component in a common multiplicity column. |
| dependency | [forcing argument after that test](Yin_C_F0639_v1.md#forcing) | Recovery with the ordinary common units on the plus copy. |
| dependency | [the same compression](Yin_C_F0639_v1.md#return) | Compression of the completed inverse off level-independent exceptions. |
| dependency | [two blocks in the second directions](Yin_C_F0645_v1.md#second) | The two signed second-direction blocks in the original order of coordinates. |
| dependency | [the mixed estimate (2)](Yin_C_F0636_v1.md#statement) | Forward and reverse leaf terms in the ordered subtraction. |
| dependency | [the initial inverse](Yin_C_F0647_v1.md#probes) | The active inverse with common physical projections. |
| dependency | [the square equations](Yin_C_F0649_v1.md#slots) | Elimination in the multi-type projected equations. |
| dependency | [for the first directions](Yin_C_F0645_v1.md#matching) | Boundary of the argument concerning first-direction matching. |
| review | [Independent review](../audits/reviews/Yin_R_F0657_v1.md#finding) | Independent review of the signed channel changes, recovery, both singular index estimates and the paired insertion. |
