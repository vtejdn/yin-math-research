---
author: Yin
---

# Simultaneous singular value tests with deterministic diagonal multipliers

<a id="statement"></a>
## Changes with finitely many scalar functions on all sites

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take the [simultaneous stack estimate (2)](Yin_C_F0705_v1.md#statement) with the same physical tuple, three groups, fixed individual coordinates, active slots, regular compact sets and sheets.
Use zero physical diagonals.
We make the following changes to its hypotheses on the additional input and output maps.
In particular the underlying upper entries require no hypothesis about common phases.

Take \(k\) deterministic diagonal site unitaries \(D_t\), including identity and closed under complex conjugation.
The list can vary with \(n\), with \(k\) fixed.
Use \(d_t(i)=(D_t)_{ii}\).
At each site \(i\) take invertible changes \(S_i,B_i\) on input and output respectively in the individual input and output algebras of the fixed three-group pencil \(H^f\).
They preserve its upper triangular flags and groups, with fixed common bounds on their norms and inverse norms.
The diagonal blocks of the new changes on the successive layers can differ from identity.
With \(J\) the fixed numerical injection of the \(m\) active coordinates write
\[
           C_i=B_i^{-1}J,\quad R_i=J^*S_i^{-1},\quad
                      L_i=J^*B_i,\qquad L_i C_i=I_m .
\]
Require only that the insertion \(\mathcal C\) and extraction \(\mathcal R\) given by \(C_i,R_i\) have expansions
\[
             C_i=\sum_t d_t(i) C^{(t)},\qquad
             R_i=\sum_t d_t(i) R^{(t)} .                             \tag{1}
\]
The coefficient matrices are common across sites, with fixed bounds.
Other entries of the changes need no such expansion.
Use the same allowed lists of active slot matrices as in the stack estimate, denoting them by \(D_\nu^{\rm act}\) here.
With the two denominator kernels \(K=\ker Q(W), L_Q=\ker Q(W)^*\) let \(\mathcal K,\mathcal L\) be the sums of their site images in the scalar channels.
Choose the ordinary omission \(T\) before the Gaussian draws as below.
Use the initial exclusion and the possible further common exclusions
\[
        E_*=\mathbb C^T+\mathcal M_*,\qquad
           \mathcal M_*=\sum_t D_t(\mathcal K+\mathcal L),
                      \qquad E\supset E_* .                          \tag{2}
\]
Neither \(E\) nor \(E_*\) has to be invariant under all \(D_t\).
For \(Z_E\) as in the stack estimate, use the middle diagonal blocks of the total output and input changes **at each site**.
Use the same singular value statistic \(b_d\) on the list \(D_\nu^{\rm act}\) and the same zero padding.

Then almost surely eventually on each compact set of regular evaluations, outside sets of planar area tending to zero, simultaneously on all sheets,
\[
       \log^+ b_d(Z_E)
         \le C\log(e n/d)+C_n\log^+(C m_n/d)+C,\quad
          C_0\log n\le d\le n,\qquad
                C_n=O(\log n),\quad C_n m_n=o(n).                    \tag{3}
\]
Here \(m_n\) is the threshold of the ordinary construction.
The conclusion is simultaneous over all the specified changes, slots and further common compressions, even if selected on the sample and level.
The ordinary preparation uses the given deterministic multipliers.
No lower bound on a nonzero singular value of their list is assumed.

<a id="argument"></a>
<a id="profiles"></a>
## Removing a few sites for deterministic profiles

A development agent for Yin obtained the following profile and Gaussian estimates on 2026-12-27.
We use the following deterministic device on fixed finite lists of scalar profiles on the sites.
For any prescribed nonnegative integer \(r\) and a list of dimension at most \(k\), outside one deterministic set of at most \(k r\) sites, every linear combination whose modulus is at most \(L\) off \(r\) sites has modulus at most \(2k L\).
To see this take \(L=1\), truncate the family to a bounded ball and take a basis of its span from its elements with volume at least half the supremum.
Every member has coefficient moduli at most two.
Remove the union of the failures of the basis, then let the truncation grow, passing to an identical exceptional set along a subsequence at fixed size.
Scaling and a limit cover every \(L\ge0\).

<a id="gaussian"></a>
## The two Gaussian widths

Use the [ordinary spatial estimate (4)](Yin_C_F0502_v1.md#ordinary) with \(A_{\rm res}\) of size \(\lfloor\sigma n\rfloor\) and \(m_n=\lfloor\theta_0 n\rfloor\) at each fixed stage, with \(\theta_0\) sufficiently small compared with \(\sigma\).
In the first range use Gaussian width \(s=\lfloor m_n/8\rfloor\) and in the second use \(s=\lfloor\kappa_0 n\rfloor\) with \(\kappa_0\) sufficiently small.
The first width uses both exterior ranges \(1\le l\le m_n\) and \(m_n<l\le\lfloor \xi_* n\rfloor\), and the second width uses just the latter.
Let \(B=A_{\rm res}\) in the first exterior range and \(B=[n]\) in the second.
Write \(b=|B|\), and take \(\eta>0\) a sufficiently small fixed constant.
For each such \(B\) choose a deterministic \(D_B\subset B\) of size at most \(k\lceil\eta b\rceil\) by the deterministic device above, with \(r=\lceil\eta b\rceil\) on this set.
Thus, for any columns \(a_t\) of the same length, writing \(a(i)=\sum_t (D_t)_{ii}a_t\) and \(q_0\) for the \(r\)-th largest \(\|a(i)\|\) on \(B\), we have
\[
                \max_{i\in B\setminus D_B}\|a(i)\|\le 2k q_0 .         \tag{4}
\]
Indeed apply the scalar bound to every unit functional on the columns.

Choose the ordinary omission \(T\) before the Gaussian draws so that the original exterior estimate on the zero-diagonal arrays holds on \(B\setminus D_B\) at both ranges.
In the first range use this smaller predetermined reserve, still of size at least \(\sigma n/2\), for choosing \(T\).
One can first order those sites before the rest of the reserve.
In the second range deleting \(D_B\) is allowed for sufficiently small \(\eta\).
Indeed the [proof of the full exterior range](Yin_C_F0416_v1.md#choice) detects a fixed positive fraction of the rows at the whole-set scale, before the final sum of squares.
Choose \(k\eta\) below half that fraction after its restoration losses, using the fixed number of letters only.
All conditions on the smaller supports and the initial omitted set can then be imposed by decreasing \(\theta_0\).
Thus \(T\) still uses only entries meeting \(A_{\rm res}\) and the auxiliary specifications.
As in the stack estimate take the initial omission large enough for the first Gaussian width and choose slow stages with \((\dim\ker Q+\log n)/m_n\to0\), \(1+c_\sigma^{-1}=O(\log n)\), \((1+c_\sigma^{-1})m_n=o(n)\).
Here \(c_\sigma\) may be the smaller first exterior constant.

For \(F=T\cup J'\) as in [the two Gaussian tests](Yin_C_F0705_v1.md#exterior), write \(I=B\setminus F\).
Let \(\Pi_F\) project off the columns of the original letters indexed by \(F\) on these rows and off the restrictions of their high left singular spaces above 3.
Then \(\Pi_F W_{j,I,F}=0\) and \(\|\Pi_F W_{j,I,[n]}\|\le3\).
The codimension in \(\mathbb C^I\) is at most \(g|F|+o(n)\) by the [high singular count](Yin_C_F0399_v1.md#proof).
For any sufficiently small fixed rank fraction relative to \(b\) this codimension and \(|F|\) are below the required fraction of \(b\) on the common events, by choosing the upper endpoint \(\xi_* n\) of the second range sufficiently small and \(\theta_0\) small in the first.

Let \(G_0\) consist of the two independent Gaussian lists, initially unmasked, with variance \(1/n\) per complex entry.
We claim that for \(Y=\sum_t D_t G_0 A_t\), simultaneously in every coefficient matrix and every \(F\) above,
\[
                  \|Y|_{I\setminus D_B}\|_{\rm HS}
                                 \le C\|\Pi_F Y|_I\|_{\rm HS} .        \tag{5}
\]
It suffices to work on one column \(a_t\) of each \(A_t\).
For the upper bound choose a maximum volume basis of the scalar profile rows on \(B\setminus D_B\).
Every \(a(i)\) there is a combination of at most \(k\) fixed \(a(i_t)\)'s with coefficient moduli at most one.
Thus the left side in one column is bounded by \(2k^2 q_0\|G_0|_B\|\le C_k q_0\sqrt{b/n}\), using (4) and the [Gaussian norm estimate](Yin_C_F0623_v1.md#certificates).

For a lower bound at \(q_0>0\) normalize \(q_0=1\).
There are at least \(\eta b/2\) rows of \(I\) with \(\|a(i)\|\ge1\).
Condition on the arrays and take any fixed \(F\).
If the right side before multiplication by \(C\) is less than \(c_0\sqrt{b/n}\), some \(w\in\ker\Pi_F\) satisfies
\[
              |(G_0)_i a(i)+w_i|\le c_1/\sqrt n
\]
on at least \(\lfloor\eta b/4\rfloor\) such rows by choosing \(c_0\) sufficiently small compared with \(c_1\sqrt\eta\).
For fixed \(a_t,w\) on any proposed subset of those rows the centered Gaussian term has complex variance at least \(1/n\).
The copied-row proof in [the cap estimate](Yin_C_F0700_v1.md#cap) gives a conditional bound \(e^{-A b}\) for any prescribed fixed \(A\).
Explicitly, use a countable dense witness with \(\|a(i)\|\ge1/2\) and separate real and imaginary thresholds \(2c_1/\sqrt n\) on that subset.
For \(M\) independent copies per row, choose \(c_1\) small for a pass probability below \(1/(2M)\).
With conditional probability at least \(1/2\) there are at most twice the subset size in total successes, including all the original successes.
Permuting copies within each row costs at most \((2/M)^{\lfloor\eta b/4\rfloor}\) for the originals all to pass any fixed such pattern.
The output patterns are given by \(O(M b)\) affine hyperplanes in at most \(4ks+2\dim\ker\Pi_F\) real variables, using the [copied-row count](Yin_C_F0401_v1.md#linear).
Take \(M\) large first, then make this dimension a sufficiently small fraction of \(b\) by the width and support choices.
The count and \(2^b\) row choices fit in the claimed bound.
The union over \(J'\) in the first range costs \(\exp(O(\theta_0\log(1/\theta_0))n)\), and in the second at most \(2^n\).
There is no union over \(T\) in the conditional experiment.
This proves (5), including the case \(q_0=0\) by (4), and summing squares proves the matrix version.

For \(Z_I=\sum_j W_{j,I,[n]}Y_j+Y|_I\) it follows that
\[
 \|Y|_{I\setminus D_B}\|_{\rm HS}\le C\left(
       \|Z_I\|_{\rm HS}+\sum_j\|Y_j|_{F^c}\|_{\rm HS}\right).
\]
Subtract this term on \(I\setminus D_B\) and apply the original exterior estimate on those rows.
This proves (9) of the two Gaussian tests with the profile terms, for the same orders of constants on both ranges.
At each fixed stage the conditional Gaussian failure bounds are exponentially small, and the constants in (5) are independent of \(\sigma\).

<a id="sources"></a>
## Projected source equations with arbitrary profiles

Use the [projected source equations](Yin_C_F0705_v1.md#sources), with \(D_t\) in place of each class projection in the extra extraction \(\mathcal E\).
Use its actual adjoint, hence \(D_t^*\), in the corresponding sources.
In each active output coordinate both auxiliary kernel images are exactly \(\mathcal M_*\) by independent choice of summands of \(Q\oplus Q^*\).
The same masked Gaussians are used on \(T^c\).
Thus the two source constraints and the extra solutions giving (3)–(4) there are unchanged.
The masking does not affect the rows in (5).

To verify the central inverse identity without assuming invariance under the multipliers, take scalar site inputs in \(E_*^\perp\).
After any of \(D_t\) each lies in \((\mathcal K+\mathcal L)^\perp\) since the adjoint multiplier is included in (2).
By (1) this applies to every channel of the input \(\mathcal C f\), and also to the adjoint input \(\mathcal R^* f\).
In the other direction the extractions acting on the two kernel spaces have outputs in \(E_*\) in every channel.
The same is true after fixed channel changes.
These are exactly the two uses of class invariance in the source identity.

In detail, after undoing the fixed changes the last source is zero by triangularity, the first is perpendicular to \(K\) and the last unknown lies in \(L_Q\).
The [middle solution calculation](Yin_C_F0628_v1.md#middle) then gives precisely the active compression of the inverse of the changed completion.
The middle source on that input is \(U_M^{-1}J_M f\), and the extraction on its middle solution is \(J_M^* V_M^{-1}\), to be followed by the projection.
The partial isometry in the completion acts only between the two kernels and the resulting extra term lies on the kernel channels just accounted for.
Here \(U_M,V_M,J_M\) have the meanings of the stack estimate, including the fixed middle changes.
For the adjoint equations interchange the two kernels and the source and extraction adjoints.
This proves the initial inverse identity and solvability on the required inputs.

<a id="transfer"></a>
## Passing to all the slots

In [the pairing calculation (5)–(7)](Yin_C_F0705_v1.md#pairing) fix one reference site \(o\).
The products used are
\[
           C_o D_\nu^{\rm act} R_i,\qquad C_i L_o .
\]
They belong respectively to the input-to-output space and the output ideal in (1) of the stack estimate, with uniform bounds.
Indeed the first uses the fixed active corner with left and right multiplication by individual algebra elements.
The second is \(B_i^{-1}JJ^* B_o\), with \(JJ^*\) in the stable output ideal.
They extend by zero on the additional copies as there.
All their coordinates in the fixed bases are bounded on the regular compact sets.
The trace-row actions from the final quotient are pointwise, so (6) and (7) of that calculation hold with the same common pair of witnesses, using \(L_o C_o=I_m\).
No positive fraction of sites having the value at \(o\) is used.

Apply [the passage from quotient norms to observations](Yin_C_F0705_v1.md#visibility) with the exterior consequence of (5).
Its translation space (10) is now the sum of the ranges of \(D_t G_0\) and the omitted letter columns.
Its dimension bound is unchanged and for each fixed erasure it is given by the independent Gaussian data, prescribed lists and the corresponding omitted records.
In the [deleted row calculation](Yin_C_F0705_v1.md#deletion) the adjusted maps are still sitewise, so restriction commutes with them using the appropriate site sets.
The dual norm identity uses the adjoint extra extraction as just specified.
All coefficient dependence in (1) has bounded degree in the common matrices, with a fixed number of parameters, as required for the sign count.

Finally use [the Gaussian transfer](Yin_C_F0705_v1.md#transfer).
Condition on the arrays and the domain projections.
The two rank losses are at most \(2kq\dim K=o(s)\) on the unmasked domains for denominator order \(q\), and the remaining Gaussian matrices on \(E_*^\perp\) are independent with the stated variances since \(T\) was chosen before these draws.
The family of compressed inverses has the same bounded-degree parameter description.
Only \(J_M^* V_M^{-1}\) and \(U_M^{-1}J_M\) occur on the sides of the fixed inverse of the completion.
These are the middle restrictions of (1) with the fixed middle changes, so their coefficient matrices can serve as free parameters.
Both transfers on the repeated scalar lists, monotonicity between the widths and the area estimate therefore prove (3) on \(E_*^\perp\).
Every further common compression intertwines the similarities and slots and can only reduce the singular values for a fixed similarity.
This proves the assertion.

## Current assessment

[Selected decision](#decision-site-multipliers-reviewed)

## Assessment history

### Decision site-multipliers-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:13 |
| status | open |
| reason | The proposed estimate uses an exceptional set for a fixed span of profiles and two projected Gaussian tests, followed by the paired source calculation. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous estimate](#statement) | Sitewise changes with common scalar functions in the insertion and extraction, followed by any further common compression. |
| argument | [Fixed lists](#profiles) | One removal for every linear combination, without a lower singular value for the list. |
| argument | [Gaussian widths](#gaussian) | Both exterior ranges, the copied-row estimate and projection off the letter columns. |
| argument | [Source equations](#sources) | Insertion, extraction and adjunction with the enlarged kernel spaces. |
| argument | [Transfer](#transfer) | Pairing, deleted rows and the return to every allowed active slot. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of the actual input in the singular sample test. |
| dependency | [simultaneous stack estimate (2)](Yin_C_F0705_v1.md#statement) | All standing physical hypotheses, stack statistic and allowed slots. |
| dependency | [ordinary spatial estimate (4)](Yin_C_F0502_v1.md#ordinary) | Two exterior ranges with a summable stage schedule. |
| dependency | [proof of the full exterior range](Yin_C_F0416_v1.md#choice) | Retained count on the full complement after dropping a small fraction. |
| dependency | [the two Gaussian tests](Yin_C_F0705_v1.md#exterior) | The two widths and the required Gaussian exterior conclusion. |
| dependency | [high singular count](Yin_C_F0399_v1.md#proof) | Number of left singular directions beyond the fixed cutoff. |
| dependency | [Gaussian norm estimate](Yin_C_F0623_v1.md#certificates) | Upper norm bound on the Gaussian rectangle. |
| dependency | [the cap estimate](Yin_C_F0700_v1.md#cap) | Permutation of independent copies at the selected rows. |
| dependency | [copied-row count](Yin_C_F0401_v1.md#linear) | Hyperplane patterns on the copies. |
| dependency | [projected source equations](Yin_C_F0705_v1.md#sources) | The extra denominator copies and the two projections. |
| dependency | [middle solution calculation](Yin_C_F0628_v1.md#middle) | Identification with the active compression for the completed square. |
| dependency | [the pairing calculation (5)–(7)](Yin_C_F0705_v1.md#pairing) | Stable actions, a fixed left inverse and the common pair of witnesses. |
| dependency | [the passage from quotient norms to observations](Yin_C_F0705_v1.md#visibility) | The translation dimension and resulting observation. |
| dependency | [deleted row calculation](Yin_C_F0705_v1.md#deletion) | Adjoint extraction and the sign count in the restriction. |
| dependency | [the Gaussian transfer](Yin_C_F0705_v1.md#transfer) | Gaussian stretch on the two spaces, area estimates and compression. |

### Decision site-multipliers-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:22 |
| status | proved |
| reason | The independent review verifies the two Gaussian widths, the kernel and adjoint calculations and the passage to further common compressions. The finite profiles are specified before sampling and the kernel projections are conditioned on only at Gaussian transfer. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous estimate](#statement) | Sitewise changes with common scalar functions in the insertion and extraction, followed by any further common compression. |
| argument | [Fixed lists](#profiles) | One removal for every linear combination, without a lower singular value for the list. |
| argument | [Gaussian widths](#gaussian) | Both exterior ranges, the copied-row estimate and projection off the letter columns. |
| argument | [Source equations](#sources) | Insertion, extraction and adjunction with the enlarged kernel spaces. |
| argument | [Transfer](#transfer) | Pairing, deleted rows and the return to every allowed active slot. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of the actual input in the singular sample test. |
| dependency | [simultaneous stack estimate (2)](Yin_C_F0705_v1.md#statement) | All standing physical hypotheses, stack statistic and allowed slots. |
| dependency | [ordinary spatial estimate (4)](Yin_C_F0502_v1.md#ordinary) | Two exterior ranges with a summable stage schedule. |
| dependency | [proof of the full exterior range](Yin_C_F0416_v1.md#choice) | Retained count on the full complement after dropping a small fraction. |
| dependency | [the two Gaussian tests](Yin_C_F0705_v1.md#exterior) | The two widths and the required Gaussian exterior conclusion. |
| dependency | [high singular count](Yin_C_F0399_v1.md#proof) | Number of left singular directions beyond the fixed cutoff. |
| dependency | [Gaussian norm estimate](Yin_C_F0623_v1.md#certificates) | Upper norm bound on the Gaussian rectangle. |
| dependency | [the cap estimate](Yin_C_F0700_v1.md#cap) | Permutation of independent copies at the selected rows. |
| dependency | [copied-row count](Yin_C_F0401_v1.md#linear) | Hyperplane patterns on the copies. |
| dependency | [projected source equations](Yin_C_F0705_v1.md#sources) | The extra denominator copies and the two projections. |
| dependency | [middle solution calculation](Yin_C_F0628_v1.md#middle) | Identification with the active compression for the completed square. |
| dependency | [the pairing calculation (5)–(7)](Yin_C_F0705_v1.md#pairing) | Stable actions, a fixed left inverse and the common pair of witnesses. |
| dependency | [the passage from quotient norms to observations](Yin_C_F0705_v1.md#visibility) | The translation dimension and resulting observation. |
| dependency | [deleted row calculation](Yin_C_F0705_v1.md#deletion) | Adjoint extraction and the sign count in the restriction. |
| dependency | [the Gaussian transfer](Yin_C_F0705_v1.md#transfer) | Gaussian stretch on the two spaces, area estimates and compression. |
| review | [Independent review](../audits/reviews/Yin_R_F0761_v1.md#finding) | Independent review of the simultaneous estimate for site-dependent insertions and extractions. |
