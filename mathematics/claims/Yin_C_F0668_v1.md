---
author: Yin
---

# Sparse tests of entry derivatives for the Moore–Penrose inverse on a full flag

<a id="statement"></a>
## One or two directions on a positive fraction of positions

Use the [joint hypotheses](Yin_C_F0628_v1.md#statement) for [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
Thus the independent Hermitian arrays satisfy (L-off) and (D-trunc), with arbitrary coupling over sizes, and
\[
             M_z=\begin{pmatrix}D_{\rm out}-z&C\\ B&Q\end{pmatrix},
               \qquad R=D_{\rm out}-C Q^\dagger B
\]
is an affine realization with \(Q(s)\) injective at the free standard semicirculars.
Write \(m\) for the output order, \(q\) for the denominator order.
Allow arbitrary fixed multiplicities and extensions in a strict flag over the finite level extension.
For each nonconstant strict type choose a marked letter active on that type.
The choices may coincide.
The marks may occur in the denominator and all of its strict factors.
We use two alternatives.

1. With no further phase hypothesis, require two directions on each marked letter.
2. Under [the signed hypotheses](Yin_C_F0655_v1.md#statement) on the entire realization require only one direction on each marked letter.
   Here after a deterministic common diagonal unitary change on the sites all active letters satisfy \((W_j^\circ)^{\mathsf T}=\sigma_j W_j^\circ\) with \(\sigma_j=\pm1\), where the circle removes the diagonal.
   Negative signs allow diagonal exceptions on \(o(n)\) sites almost surely.
   Use one mark per orbit of the signed transpose, and test the entries after the site change.

More precisely, fix \(\delta>0\).
For a sufficiently large fixed \(a_*>0\) the following is enough.
On each required letter, at a deterministic set of at least \(\delta n^2\) strict upper positions, require the [conditional law test](Yin_C_F0629_v1.md#statement) with the indicated number of directions.
For each such position \(e\) the normalized law dominates the sum, with weights \(a_*/n\) each, of one or two laws of the form
\[
   c+\omega_{er}T,\qquad |\omega_{er}|=1,\quad T\in\mathbb R,\qquad
   \sup_{u\in\mathbb R}\Pr\{|T-u|\le e^{-b_n}\mid c,e,r\}\le q_n .     \tag{1}
\]
The bound holds almost surely in the component.
The offset \(c\) can be random and the unit directions are deterministic.
Use \(b_n\to\infty\), \(b_n=o(n)\).
In the first option impose
\[
             |\operatorname{Im}(\omega_{e1}\overline{\omega_{e2}})|
                                                     \ge e^{-b_n}.
\]
In the second take \(\bar\omega_{e1}=\sigma_*\omega_{e1}\) for the marked letter \(*\).
These conditions are on the indicated positions only.
No extra bound on the other laws or on diagonal growth is imposed.

If \(\sum_n q_n<\infty\), then almost surely
\[
                 \mu_{R(W)}\Longrightarrow
                   \mu^{\rm Br}_{D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)}.    \tag{2}
\]
If \(q_n\to0\), the same conclusion holds in probability.
Use normalized channel trace and affiliated inverse, and eigenvalue weights \(1/(mn)\) with algebraic multiplicity.
Both conclusions include weak convergence of the mean probabilities and convergence of the potentials centered by their unit disk means locally in every finite power in the indicated mode and in all positive finite moments of the corresponding disk norm errors.
A deterministic subsequence is permitted.

We prove relative derivative estimates for a fixed finite list of polynomials on the initial inverse with no endpoint restrictions at all.
The constant \(a_*\) may be chosen in terms of the list, the fixed channel data and \(\delta\).
For (2) we only need lists fixed by those data.
The proof gives [a deterministic measurement implication](#transfer) on the simultaneous ordinary tests, usable also with other ways to obtain the entry derivatives.

<a id="argument"></a>
<a id="scalar"></a>
## Recovering stable multiples of a row observation

Use [the ordinary construction](Yin_C_F0502_v1.md#ordinary) with omitted sites \(T_0\), reserved sites \(A_{\rm res}\) and \(O=T_0^c,\ O_1=O\setminus A_{\rm res}\).
Where necessary include the negative diagonal exceptions in the signed case as in [the signed setup](Yin_C_F0655_v1.md#physical).
Write \(\mathcal J=\sum_j\operatorname{ran}W_{j,O,T_0}\).
Consider a fixed square affine tuple \(N\) over the level extension with a fixed invertible substitution as in [the minimal observation system](Yin_C_F0622_v1.md#statement).
Put \(R_0\) equal to a fixed channel matrix in the stable power of the normalized input noise ideal, as in [the channel algebra construction](Yin_C_F0628_v1.md#actions).
This includes unamplified blocks of the amplified ideal.
The same reasoning works for the opposite orientation by transposition and conjugating the letters.

Take a fixed bounded number of solution columns \(x_\nu\) on \(O\), with forces supported on a bounded number of sites in \(O_1\) modulo \(\mathcal J\) in each channel.
For rows \(\rho_\nu\) stack, in copy \(r\) of the tuple \(N\), the column
\[
                   b_r=\sum_\nu(\rho_\nu)_r x_\nu .
\]
The number of copies is the channel order, with trace observation \(\sum_\nu\rho_\nu x_\nu(i)\).
Here \(x_\nu(i)\) denotes the column at site \(i\).
Allow an additional residual in the equations for these **stacked copies** of total Euclidean norm \(E\).
Thus the following assertion also applies to approximate equations if it is this weighted residual that is bounded.
Use any prescribed fixed \(0<\eta<1\).
Almost surely eventually, on all regular compact sets after the fixed finite exclusions for these systems and \(\eta\), the implication
\[
 \begin{split}
 \left|\sum_\nu\rho_\nu x_\nu(i)\right|&\le L
                                       \quad\text{on at least }\eta n\text{ sites}\\
 \Longrightarrow\quad
 \max_{l\in O}\left|\sum_\nu\rho_\nu R_0 x_\nu(l)\right|
                      &\le e^{C(\log n)^2}(E+L)                      \tag{3}
 \end{split}
\]
holds simultaneously in the data, with \(E,L\ge0\).
The input bounds do not involve the row norms or norms of the omitted or sparse forcing.

Indeed in the minimal row system on the copies take the [last quotient after removing common kernels](Yin_C_F0622_v1.md#reconstruct), with input \(v\).
The observation after inserting \(R_0\) is a bounded row on \(v\), since that multiplier is a linear combination of words with arbitrarily many noise letters by [the stable trace argument](Yin_C_F0623_v1.md#active).
This argument uses the stable power only for the multiplier.
It does not require the observation itself to survive.
Apply [the vector estimate (2)](Yin_C_F0494_v1.md#statement) in [the form for the trace (18)](Yin_C_F0623_v1.md#spread) after omitting the sparse sites too and keeping a fixed fraction of the observed sites.
The free omitted columns include the columns from those additional sites.
Apply the estimate to the actual evaluated finite equations with residual of norm at most \(C E\) as in the minimal observation proof.
Their observed part has norm at most \(C\sqrt n L\).
For any sufficiently small fixed \(\xi>0\), at most \(\xi n/2\) sites can therefore have \(\|v(i)\|>C_\xi(E+\sqrt n L)/\sqrt n\), increasing the constant if necessary.
In particular the sum of squared site norms after its first \(\lfloor\xi n\rfloor\) terms in decreasing order is at most \(C'(E^2+n L^2)\).

Use the [ordinary recurrence with a residual](Yin_C_F0502_v1.md#spread) on all of \(O\) for this last quotient.
Its stacked noise maps have a uniformly bounded left inverse and the drift is bounded on these compact sets.
For the decreasing site norms \(u_i\) take \(f(l)=\sum_{i>l}u_i^2+C_0 E^2\) with \(C_0\) large enough for the fixed row changes.
In the first range the sparse sources miss the reserved rows, and in the second add those sites to the top \(l\) sites in the exterior test.
The omitted forces have the allowed column form on both ranges.
Thus \(f(l-1)\le(1+C(1+c_l^{-1})/l)f(l)\) up to \(\lfloor\xi n\rfloor\), taking \(\xi\) below the upper endpoint and using the exterior constants \(c_l\) there.
The product is at most \(e^{C'(\log n)^2}\).
This bounds the whole norm of \(v\), proving (3), including when the last quotient is empty.

<a id="two"></a>
### Testing both sites

For another bounded list \(y_\nu\) satisfying the transposed equations on \(O\), with the corresponding allowed sparse and omitted forces, let
\[
                        U_{il}=\sum_\nu a_\nu y_\nu(i)^{\mathsf T}
                                                   A x_\nu(l)
\]
for a fixed channel matrix \(A\) and arbitrary complex numbers \(a_\nu\).
Use exact equations modulo the allowed forces for now.
If \(|U_{il}|\le L\) on at least \(\eta n^2\) ordered pairs in \(O_1\times O_1\), then for every fixed \(R_0\) as in (3) and \(L_0\) in the stable output ideal,
\[
   \max_{i,l\in O}
      \left|\sum_\nu a_\nu y_\nu(i)^{\mathsf T}
                           L_0 A R_0 x_\nu(l)\right|
                       \le e^{C(\log n)^2}L .                        \tag{4}
\]
Indeed a set of at least \(\eta n/2\) first sites has at least \(\eta n/2\) corresponding second sites each.
At a fixed such first site use (3) with \(\rho_\nu=a_\nu y_\nu(i)^{\mathsf T}A\), obtaining the bound with \(A R_0\) for every \(l\).
Then for each \(l\) apply (3) to the opposite list with rows \(a_\nu(A R_0 x_\nu(l))^{\mathsf T}\), on the first sites.
The multiplier \(L_0^{\mathsf T}\) belongs to its stable input ideal by transposing the generators using the transposed substitution.
This proves (4) by increasing the constant.
All scalars can depend on the entire sample and the level.
For any fixed finite list of multipliers we use the same test by intersection.

<a id="transfer"></a>
## From entry derivatives to directions on whole types

Use the [initial inverse on the three groups](Yin_C_F0659_v1.md#slots)
\[
                     X=I^*J^*G J I,\qquad \Delta=\det G^{-1}
\]
in the [unrestricted channel bases](Yin_C_F0628_v1.md#units) or [signed channel bases](Yin_C_F0653_v1.md#signed).
Here \(G\) is the inverse after adjoining the independent transverse Gaussian border of width \(k=\dim\ker Q\) to \(H\), the physical tuple with diagonal \(Q^*,M_z,Q^*\) in triangular order.
In these coordinates \(J\) inserts the nonconstant channels in the middle and \(I\) inserts \(O_1\).
There are no oblique projections.
At regular levels of invertibility every physical column \(G J I f\) with \(f\) supported on a bounded number of sites obeys the equations for \(H\) on \(O\) with just the indicated forces.
Indeed in the original coordinates the equation of the last group in triangular order has zero source.
Projection onto its cokernel kills the border term by transversality as in [the smaller system](Yin_C_F0655_v1.md#unprojected).
The transpose list has the same property on the opposite orientation.
Restriction leaves precisely the additional omitted columns allowed in (3).
These assertions hold at the actual width with no norm requirement on the inverses.

Take a fixed finite list of [polynomials with the indicated variable identifications](Yin_C_F0667_v1.md#statement), even permitting one variable to be used in both roles.
The norm \(\|p\|_X\) uses the initial unit balls with the same identifications.
For a marked letter with physical coefficient \(A\) and for \(i,l\in O_1\) set
\[
   T_{il}(\xi)=D p_X(\xi)\big[I^*J^*G I_i A\pi_l G J I\big],
\]
where \(D\) differentiates in \(X\) only, \(\xi\) denotes the probe variables and \(I_i,\pi_l\) are the full physical site maps.
An entry derivative in a unit direction \(\omega\) at \(i<l\), holding the width and all slots fixed, is
\[
                        -\omega T_{il}-\bar\omega T_{li}.             \tag{5}
\]
For each monomial in the scalar coordinates of \(\xi\), its coefficient in \(T_{il}\) is of the form \(U_{il}\) above with a bounded list,
\[
              x_\nu=G J I f_\nu,\qquad
                    y_\nu=G^{\mathsf T}J I g_\nu ,
\]
where \(f_\nu,g_\nu\) are coordinate columns with the indicated channel and copy positions.
Indeed expand each pairing and differentiate one occurrence at a time.
On fixing a monomial of bounded degree, there are only boundedly many assignments of its variables to these slots.
The coefficients \(a_\nu\) are products of the scalar coefficients and undifferentiated pairings at coordinates.
The number of possible monomials is polynomial in \(n\), and the list length for each is fixed independently of \(n\).

Suppose first that \(\|\omega T_{il}+\bar\omega T_{li}\|_{\max}\le L\) in maximum absolute coefficient norm for both directions on at least \(\eta n^2\) positions in \(O_1\) of the marked letter.
The angle bound gives \(|U_{il}|\le e^{b_n}L\) on these positions, for each such coefficient, by the two-by-two inverse formula.
Use (4) with \(N=H\) and [the designated pairing (13)](Yin_C_F0628_v1.md#units) using this mark for the type in question.
The two stable multipliers give precisely the common coordinate map from input to output on this type, up to a nonzero scalar with bounded reciprocal on regular compact sets.
Thus the coefficient of \(\partial_V p_X\) for any coordinate insertion
\[
               V=[I_{m_a}\otimes u w^{\mathsf T}]_a
\]
is bounded by \(e^{b_n+C(\log n)^2}L\), where \(u,w\) range over coordinate vectors of a single physical copy.
In fact with the common channel matrix in place of \(A\), the expression in (4) is just this coefficient at the two sites of \(u,w\), by the definition of \(X\).
The selected noise in the final basis change is taken to be the mark for each type.

In the signed option take
\[
       N_j=\operatorname{diag}(H_j,\sigma_j H_j^{\mathsf T}),
       \qquad
       \widetilde x_\nu=(x_\nu,y_\nu),\qquad
       \widetilde y_\nu=(y_\nu,x_\nu).
\]
Here \(\sigma_0=1\).
Use \(W\) for the combined input and \(W^{\mathsf T}\) for its transpose equations.
On \(O\) and on the crossing rectangles these are exact equations of the required form with the two coordinate sources, by the common sign assumption and the omission of the diagonal exceptions.
The combined observation for coefficient \(N_*\) is \(U_{il}+\sigma_* U_{li}\).
It is controlled on the indicated fraction by just one bound in (5), since \(\bar\omega=\sigma_*\omega\).
Use the two stable multipliers of [the first product after (S9)](Yin_C_F0653_v1.md#recovery) on the two sides in (4), with the pure common unit on the left and the inverse corner factor on the right.
Their product with \(N_*\) in the middle equals
\[
                      \mathbf C_{a,j} S_a \mathbf D_{a,k'}
\]
for any two channel coordinates \(j,k'\), where \(S_a=\operatorname{diag}(I_{m_a},\tau_a I_{m_c})\) for \(c=\bar a\).
The second summand uses \(\widetilde x_\nu\) and \(\widetilde y_\nu\) in reversed roles.
Transposing its scalar contraction gives precisely the coefficient in the paired insertion
\[
                V=[I_{m_a}\otimes u w^{\mathsf T}]_a+
                         \tau_a[I_{m_c}\otimes w u^{\mathsf T}]_c .
\]
This covers a missing partner and both signs of a fixed point.
Thus in this case the bound is \(e^{C(\log n)^2}L\).

In either option, expanding in coordinate insertions and then in monomials costs only a polynomial factor in \(n\).
The resulting estimate applies on the full probe balls to every allowed unit-ball insertion, with neither endpoint restricted.
It includes zero coefficient bounds.

<a id="sample"></a>
## Sampling the derivatives

For each marked letter use its one or two directions as a population of tests on the prescribed positions.
Use the components with masses exactly \(a_*/n\) and put the rest of the law in a residual component.
Draw these labels independently.
For any coupling they can be adjoined by conditional sampling at the realized entries.
A test is selected if its own component is used.
The following sampling implication holds simultaneously for the coefficient matrices of (5), even though the inverse and the selected tests use the same array.

For clarity fix any threshold \(D\ge0\), allowing it to be a parameter, and extend \(x_\nu(i),y_\nu(i)\) by zero outside \(O_1\) for the sampling test only.
For one coefficient let \(U_{il}\) be its uncombined value and use
\[
                        Z_{er}=\omega_{er}U_{il}
                                       +\bar\omega_{er}U_{li}.
\]
If at least \(1/4\) of the population has \(|Z_{er}|>nD\), then at least \(c n\) of the selected tests have \(|Z_{er}|>D\) for some fixed \(c>0\), apart from summably small failures.
The asserted event holds for **all** choices of the bounded lists of vectors in (4), the coefficients \(a_\nu\) and the threshold.
In particular the choice of omitted sites is allowed via the zero padding.

This is [the sparse sampling argument](Yin_C_F0629_v1.md#sample) with the following parameters.
Absorb the scalars and the fixed matrix \(A\) into the rows \(y_\nu(i)^{\mathsf T}\), now arbitrary.
Then \(Z_{er}\) is bilinear in lists of at most \(C n\) real variables in total.
Use the block polynomials \(\sum |Z_{er}|^2\) and \(e^{100}L_0 D^2\) of degree at most four, for the fixed block length \(L_0\) in that argument.
For \(D>0\) any block of all failures is strong, and a weak block must miss the whole large population since \(n^2>e^{200}L_0\) eventually.
Use the same word count and monomial bound with this variable count.
It gives \(c n\) successes among \(C' n\) draws with exponentially small failure, for suitable fixed constants.
Conditioning on distinct positions costs a bounded factor since there are at least \(\delta n^2\) positions.
In both the one- and two-direction cases the selected positions given their count are uniform without replacement, with uniform independent directions in the prescribed lists.
Choose \(a_*\) sufficiently large that the binomial lower tail below \(C'n\) is exponentially small.
The resulting simultaneous assertion for \(D>0\) extends to \(D=0\) by using arbitrarily small positive thresholds in the finite population.
Take the fixed union over the widths and letters required by the list of polynomials.

<a id="conditional"></a>
## The conditional polynomial bound

Fix a level, a selected test and a polynomial \(p\) of degree at most \(s\ge1\) in the pairings.
With \(k\) fixed, consider the two polynomials in the single variable \(T\) in (1)
\[
                     p_0=\Delta^s,\qquad
                     p_1=\Delta^s p_X
\]
where the second takes values in the coefficient space of polynomials in \(\xi\), with supremum norm on the initial probe balls.
All changes in \(G^{-1}\) as \(T\) varies have rank at most \(2d\) with \(d=m+3q\).
Thus the two degrees in \(T\) are at most \(2ds\), by the determinant and adjugate formulas.
Use the [conditional derivative argument (7)](Yin_C_F0629_v1.md#derivative), which applies to a norm on any coefficient space and whose constant depends on this degree only.

More explicitly, condition on the offset, label, all the other entries and all the independent Gaussian lists, drawn at every possible width.
The ordinary and reserved sets are fixed for a tested entry with both sites in \(O_1\), by the ordinary choice before exposing those entries.
Only \(k\) has to be retained here.
Using a largest attainable nonzero minor of \(Q\), it has its generic value except at at most \(2q\) points of \(T\), since that rank change is supported on two sites.
Apply the polynomial estimate with the generic width before imposing any open rank or determinant condition.
It gives, where the actual matrix is invertible, outside conditional probability at most \(C q_n\),
\[
                       \|\omega_{er}T_{il}+\bar\omega_{er}T_{li}\|
                                    \le C e^{b_n}\|p\|_X .            \tag{6}
\]
Indeed differentiate \(p_1/p_0\) with \(p_0\ne0\) and use (5).
The norm on the left is the supremum over all the identified probe variables.
This argument includes zero norm and takes no derivative of a variable-rank Moore–Penrose map.
The exceptional probability counts only the event with both sites in \(O_1\) and with the actual inverse defined.
The finitely many singular levels for each sample can be ignored in area.

Use Cauchy's formula on coordinate polydisks with radii a fixed constant times \(1/\sqrt n\) inside the balls.
The maximum absolute coefficient in (6) is bounded by
\[
                        D=n^{C'}e^{b_n}\|p\|_X
\]
for a sufficiently large fixed \(C'\).
For fixed levels the expected number of selected exceptions is at most \(C'' n q_n\) by summing the conditional probabilities with their component weights.
Integrating on bounded disks, counting the finitely many sheets, shows that the area where at least \(c n\) selected exceptions occur tends to zero almost surely under summability and in probability under \(q_n\to0\).
This is [the integrated counting argument](Yin_C_F0629_v1.md#assembly) and does not require the test failures to be independent.

On the remaining levels, for each coefficient fewer than \(1/4\) of all tests exceed \(nD\) by the simultaneous sampling implication.
Thus in the two-direction case more than half of the prescribed positions pass both tests for that coefficient, and in the signed case more than half pass the one test.
Removing the sites outside \(O_1\) costs \(o(n^2)\).
Use (4) at \(\eta=\delta/4\), separately for each coefficient, since its implication was simultaneous.
Applying the transfer from (5) with \(L=nD\) and increasing a fixed constant gives
\[
                         \max_{\xi,V}|\partial_V p_X(\xi)|
                        \le e^{2b_n+C(\log n)^2}\|p\|_X .             \tag{7}
\]
The two powers of \(e^{b_n}\) cover the conditional and angular losses.
Each case uses all the coordinate insertions of its own class.
All comparisons use one initial inverse for the whole finite list.

<a id="conclusion"></a>
## The common determinant

Use [the fixed-rank determinant test](Yin_C_F0667_v1.md#statement) with all types unconstrained in the first case, and weight zero on constrained orbits in the signed case.
A missing partner in that case gives an unconstrained singleton.
The polynomial list there can be fixed before the choice of the constant \(a_*\).
Take the rank in the [unrestricted comparison](Yin_C_F0639_v1.md#statement) or the [constrained comparison](Yin_C_F0651_v1.md#statement).
In the signed case use [the two signed cutoffs](Yin_C_F0653_v1.md#cutoffs).
The [rank check by triangular repair](Yin_C_F0667_v1.md#arrays) holds by the [initial rank and compression calculation](Yin_C_F0647_v1.md#probes).
Use common real site isometries on both sides, adding the conjugates of all omitted ranges and ensuring even remaining dimension when necessary.
Removing the oblique maps in the initial inverse leaves the same pairing on the final compression, as already verified in the smaller system.
The unpaired version needs no phase separation, since (7) there follows from the two actual directions themselves.

The right side factor in (7) has logarithm \(o(n)\).
Thus the logarithm of the required maximum is \(o(n)\) in area with the indicated almost sure or probability convention.
The empty list requires no additional step.
This proves (2) by the comparison, using the [subsequence argument](Yin_C_F0664_v1.md#limit) in the probability case.
The same argument and the [centered kernel bound](Yin_C_F0510_v1.md#centering) give the mean and moment conclusions.

## Current assessment

[Selected decision](#decision-sparse-reviewed)

## Assessment history

### Decision sparse-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:54 |
| status | open |
| reason | Recovering a monomial coefficient at two sites gives a common insertion by the stable input and output maps. The resulting simultaneous tests and probability comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sparse directions](#statement) | Two directions without phase conditions, or one under exact off-diagonal signs, for all fixed flags and both convergence modes. |
| argument | [Stable multiples](#argument) | Whole proof for scalar and paired derivatives and the limit. |
| support | [Two sites](#two) | Using the single-orientation observation twice with varying rows. |
| support | [Entry derivatives](#transfer) | Monomial coefficients, combined signed tuple and both endpoint orders. |
| support | [Sampling](#sample) | Uniform sample in a population with one or two directions. |
| support | [Conditioning](#conditional) | Dimension strata, vector-valued polynomial bound, integration and (7). |
| support | [Determinant](#conclusion) | Fixed rank after compression for the two specified choices. |
| dependency | [joint hypotheses](Yin_C_F0628_v1.md#statement) | Ordinary hypotheses, free and finite conventions and the full flag. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose convention for the affine realization. |
| dependency | [the signed hypotheses](Yin_C_F0655_v1.md#statement) | Exact signs on all active letters with permitted diagonal exceptions. |
| dependency | [conditional law test](Yin_C_F0629_v1.md#statement) | Conditional real component hypothesis in the two-direction case. |
| dependency | [the ordinary construction](Yin_C_F0502_v1.md#ordinary) | Ordinary and reserved sites and exterior range. |
| dependency | [the signed setup](Yin_C_F0655_v1.md#physical) | Choice of omissions for the signed tuple. |
| dependency | [the minimal observation system](Yin_C_F0622_v1.md#statement) | Row spaces and fixed substitution over the finite extension. |
| dependency | [the channel algebra construction](Yin_C_F0628_v1.md#actions) | Stable noise ideals in the normalized input and output algebras. |
| dependency | [last quotient after removing common kernels](Yin_C_F0622_v1.md#reconstruct) | Removing common kernels and obtaining the final coordinate equations. |
| dependency | [the stable trace argument](Yin_C_F0623_v1.md#active) | Detection of all stable products by the quotient trace row. |
| dependency | [the vector estimate (2)](Yin_C_F0494_v1.md#statement) | Vector norm bound on a fraction of sites with the residual retained. |
| dependency | [the form for the trace (18)](Yin_C_F0623_v1.md#spread) | Use of the vector estimate on the trace copies with omitted columns. |
| dependency | [ordinary recurrence with a residual](Yin_C_F0502_v1.md#spread) | From a tail estimate to all ordinary sites when there are boundedly many sparse sources. |
| dependency | [initial inverse on the three groups](Yin_C_F0659_v1.md#slots) | Raw inverse without oblique restrictions. |
| dependency | [the designated pairing (13)](Yin_C_F0628_v1.md#units) | Separated coordinate actions by stable products, independently of any phase hypothesis. |
| dependency | [signed channel bases](Yin_C_F0653_v1.md#signed) | Combined algebraic flag and the signed pairs. |
| dependency | [the smaller system](Yin_C_F0655_v1.md#unprojected) | Border transversality and shared final pairing. |
| dependency | [the fixed-rank determinant test](Yin_C_F0667_v1.md#statement) | Polynomial tests with shared variables at fixed rank. |
| dependency | [the two stable multipliers at (S9)](Yin_C_F0653_v1.md#recovery) | Signed expression for the common maps on the two sides of one coefficient. |
| dependency | [the sparse sampling argument](Yin_C_F0629_v1.md#sample) | Uniform word estimate, sample size and selection without replacement. |
| dependency | [conditional derivative argument (7)](Yin_C_F0629_v1.md#derivative) | Derivative on the finite-dimensional normed coefficient space and generic width. |
| dependency | [the integrated counting argument](Yin_C_F0629_v1.md#assembly) | Integration of failures without conditioning on a fixed spectral level. |
| dependency | [unrestricted comparison](Yin_C_F0639_v1.md#statement) | Cutoff for arbitrary repetitions. |
| dependency | [constrained comparison](Yin_C_F0651_v1.md#statement) | Transpose-preserving maximum with even alternating dimension. |
| dependency | [the two signed cutoffs](Yin_C_F0653_v1.md#cutoffs) | Both singular index estimates for the chosen signed bases. |
| dependency | [rank check by triangular repair](Yin_C_F0667_v1.md#arrays) | Checking the rank and nullity and using the compressed inverse. |
| dependency | [initial rank and compression calculation](Yin_C_F0647_v1.md#probes) | Agreement on the final complements and the initial ranks. |
| dependency | [subsequence argument](Yin_C_F0664_v1.md#limit) | Subsequence extraction on disks on the auxiliary extension. |
| dependency | [centered kernel bound](Yin_C_F0510_v1.md#centering) | Local moments of the centered potential errors. |

### Decision sparse-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T21:03 |
| status | proved |
| reason | The independent review verifies the two uses of the quotient observation, both coefficient transfers, simultaneous sampling and all the convergence modes. The signed reference now specifies the first product immediately after (S9), with only one inverse corner factor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sparse directions](#statement) | Two directions without phase conditions, or one under exact off-diagonal signs, for all fixed flags and both convergence modes. |
| argument | [Stable multiples](#argument) | Whole proof for scalar and paired derivatives and the limit. |
| support | [Two sites](#two) | Using the single-orientation observation twice with varying rows. |
| support | [Entry derivatives](#transfer) | Monomial coefficients, combined signed tuple and both endpoint orders. |
| support | [Sampling](#sample) | Uniform sample in a population with one or two directions. |
| support | [Conditioning](#conditional) | Dimension strata, vector-valued polynomial bound, integration and (7). |
| support | [Determinant](#conclusion) | Fixed rank after compression for the two specified choices. |
| dependency | [joint hypotheses](Yin_C_F0628_v1.md#statement) | Ordinary hypotheses, free and finite conventions and the full flag. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose convention for the affine realization. |
| dependency | [the signed hypotheses](Yin_C_F0655_v1.md#statement) | Exact signs on all active letters with permitted diagonal exceptions. |
| dependency | [conditional law test](Yin_C_F0629_v1.md#statement) | Conditional real component hypothesis in the two-direction case. |
| dependency | [the ordinary construction](Yin_C_F0502_v1.md#ordinary) | Ordinary and reserved sites and exterior range. |
| dependency | [the signed setup](Yin_C_F0655_v1.md#physical) | Choice of omissions for the signed tuple. |
| dependency | [the minimal observation system](Yin_C_F0622_v1.md#statement) | Row spaces and fixed substitution over the finite extension. |
| dependency | [the channel algebra construction](Yin_C_F0628_v1.md#actions) | Stable noise ideals in the normalized input and output algebras. |
| dependency | [last quotient after removing common kernels](Yin_C_F0622_v1.md#reconstruct) | Removing common kernels and obtaining the final coordinate equations. |
| dependency | [the stable trace argument](Yin_C_F0623_v1.md#active) | Detection of all stable products by the quotient trace row. |
| dependency | [the vector estimate (2)](Yin_C_F0494_v1.md#statement) | Vector norm bound on a fraction of sites with the residual retained. |
| dependency | [the form for the trace (18)](Yin_C_F0623_v1.md#spread) | Use of the vector estimate on the trace copies with omitted columns. |
| dependency | [ordinary recurrence with a residual](Yin_C_F0502_v1.md#spread) | From a tail estimate to all ordinary sites when there are boundedly many sparse sources. |
| dependency | [initial inverse on the three groups](Yin_C_F0659_v1.md#slots) | Raw inverse without oblique restrictions. |
| dependency | [the designated pairing (13)](Yin_C_F0628_v1.md#units) | Separated coordinate actions by stable products, independently of any phase hypothesis. |
| dependency | [signed channel bases](Yin_C_F0653_v1.md#signed) | Combined algebraic flag and the signed pairs. |
| dependency | [the smaller system](Yin_C_F0655_v1.md#unprojected) | Border transversality and shared final pairing. |
| dependency | [the fixed-rank determinant test](Yin_C_F0667_v1.md#statement) | Polynomial tests with shared variables at fixed rank. |
| dependency | [the first product after (S9)](Yin_C_F0653_v1.md#recovery) | Signed expression for the common maps on the two sides of one coefficient. |
| dependency | [the sparse sampling argument](Yin_C_F0629_v1.md#sample) | Uniform word estimate, sample size and selection without replacement. |
| dependency | [conditional derivative argument (7)](Yin_C_F0629_v1.md#derivative) | Derivative on the finite-dimensional normed coefficient space and generic width. |
| dependency | [the integrated counting argument](Yin_C_F0629_v1.md#assembly) | Integration of failures without conditioning on a fixed spectral level. |
| dependency | [unrestricted comparison](Yin_C_F0639_v1.md#statement) | Cutoff for arbitrary repetitions. |
| dependency | [constrained comparison](Yin_C_F0651_v1.md#statement) | Transpose-preserving maximum with even alternating dimension. |
| dependency | [the two signed cutoffs](Yin_C_F0653_v1.md#cutoffs) | Both singular index estimates for the chosen signed bases. |
| dependency | [rank check by triangular repair](Yin_C_F0667_v1.md#arrays) | Checking the rank and nullity and using the compressed inverse. |
| dependency | [initial rank and compression calculation](Yin_C_F0647_v1.md#probes) | Agreement on the final complements and the initial ranks. |
| dependency | [subsequence argument](Yin_C_F0664_v1.md#limit) | Subsequence extraction on disks on the auxiliary extension. |
| dependency | [centered kernel bound](Yin_C_F0510_v1.md#centering) | Local moments of the centered potential errors. |
| review | [Independent review](../audits/reviews/Yin_R_F0672_v1.md#finding) | Independent review of sparse derivative tests for arbitrary flags in the one- and two-direction cases. |
