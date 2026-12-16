---
author: Yin
---

# Counting comparisons of algebraic minors on small disks

<a id="statement"></a>
## Sampling on a regular sheet

Fix a finite extension of \(\mathbb C(z)\) and a finite list of generators for polynomial expressions in the field as in the [algebraic area estimate](Yin_C_F0423_v1.md#statement).
Use one open disk of regular evaluations, with its closure in a larger disk of regular evaluations for all the sheets and generators, after the finite exclusions there.
Use any fixed branch on that larger disk.
All constants can be taken common to finitely many such charts and branches.

For fixed \(\gamma>0\), use disks \(D\) of positive radius \(r\), center \(z_0\), with \(D^+=n^\gamma D\) contained in the given disk, using concentric enlargements.
Let \(\Lambda_D\) be the [annulus law](Yin_C_F0469_v1.md#statement) choosing uniformly a radius \(R=4^j r\), \(j\ge1,\ 8R\le n^\gamma r\), and then uniformly in area on the annulus of radii \(R,2R\).
Let \(P\) have entries given by polynomials in the generators of degree at most \(m\), with arbitrary complex coefficients, taking values in any finite-dimensional complex normed space.
Use \(\|P\|_E=\sup_E\|P(z)\|\).

For fixed \(0<\delta\le1\) there are \(c,C>0\) such that for all sufficiently large \(n\) and any real \(B\),
\[
       \Lambda_D\{\log\|P(z)\|\le B\}\ge\delta
           \quad\Longrightarrow\quad
           \log\|P\|_{2D}\le B+C(m+1)n^{-c}.                          \tag{1}
\]
In particular if \(m\le C_1 n\), for fixed \(A>0,\ \xi>0\), the law gives
\[
          \|P(z)\|\ge e^{-\xi n/(\log n)^A}\|P\|_D                     \tag{2}
\]
with probability tending to one uniformly.
If only the chart and the degree of \(P\) are fixed, the normalized area mean on **any** subdisk of the original disk of
\(\log\|P\|_{\rm subdisk}-\log\|P(z)\|\) is at most \(C(m+1)\) for nonzero \(P\).
This last constant is independent of the subdisk, coefficients, target space and norm.

<a id="comparison"></a>
## Two families measured at possibly different radii

Use the [objects and labels](Yin_C_F0491_v1.md#statement) with the same constants \(\chi,C,L\) and word length \(k\).
Fix \(A,\gamma,C_1>0\) and set \(g=n/(\log n)^A\).
A witness gives a disk as above and a pair of Hilbert-space-valued functions \(P_{o\lambda},Q_{o\lambda}\) for each object and label, of the indicated algebraic degrees at most \(C_1 n\) on its branch.
The functions may vanish identically.
Their target spaces, coordinates and inner products are fixed per label at this size, with finitely many coordinates but no uniform dimension bound.
Require the following common description at a single sample point \(z\).
There is a list of \(d\) real numbers depending on the witness and \(z\) in which every component of every value is a prescribed complex polynomial of degree at most \(D_0\ge1\).
These polynomials are fixed before the choice of witness.
For example, the list may include coordinates of two frames, values of the generators and extra scale variables.
The components, after substitution, must still have the stated algebraic degree bound.

For any real \(B\) chosen by the witness, call a label strong or weak under the respective tests
\[
\begin{array}{ll}
       \|P_{o\lambda}\|_{D^+}\le e^B\|Q_{o\lambda}\|_D ,
                                             &\text{strong},\\[2mm]
       \|P_{o\lambda}\|_D\le e^{B+g}\|Q_{o\lambda}\|_{D^+} ,
                                             &\text{weak}.
\end{array}                                                             \tag{3}
\]
An object passes if it has at least one passing label.
If \(d(1+\log D_0)\le c_1 k\) for a sufficiently small constant depending only on \(\chi,C\), the word fraction bound \(n^{-\chi k/100}\) of the cited count holds with (3).
In particular under the [independent marking hypotheses](Yin_C_F0491_v1.md#marks) there, for \(k=\lfloor\delta_0 n b_n\rfloor\) with fixed \(\delta_0>0\), the probability of \(k\) disjoint marked strong objects and at most \(n^{-\chi}|\mathcal O|\) weak objects for a common witness is at most \(e^{-\chi k\log n/200}\) for large \(n\).
Here disjoint means disjoint sets of marked positions.
The witness, its disk and \(B\) can all depend on the configuration.
The argument applies equally to a singleton parameter space with arbitrary numerical evaluations satisfying the common polynomial description, using point norms everywhere in (3).

This develops the [sheet proposal](../ledger/Yin_L_F0080_v13.md#sheets) for [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
Testing the ratio of two suprema permits zeros of a denominator.
The conclusion does not bound a pointwise quotient at those zeros.

<a id="deficit"></a>
## The initial deficit on an arbitrary subdisk

First let \(P\) be scalar and nonzero.
Choose an intermediate concentric enlargement of the original fixed chart disk whose closure is inside the larger regular chart.
The number of zeros of \(P\), with multiplicity, in the intermediate disk is \(O(m+1)\).
Indeed use the [multiplication matrices](Yin_C_F0423_v1.md#basis) of the generators with one fixed common denominator.
The multiplication matrix of \(P\) has entries with that denominator to power \(m\) and numerators of degrees \(O(m+1)\).
The denominator has no zeros in the charts by the exclusions.
The determinant for multiplication by \(P\) is a nonzero rational function with numerator degree \(O(m+1)\), since the extension degree is fixed.
By the [evaluation identity](Yin_C_F0423_v1.md#curve) this function is the product over the sheets, each factor holomorphic here.
Every zero on our sheet thus contributes at least its order to the numerator.

Take the monic polynomial \(p\) with those zeros, repeated with multiplicities and with value one for the empty product.
Then
\[
                         H=\log|P/p|-\log c_P
\]
is harmonic throughout that intermediate disk after removing the singularities, where \(c_P>0\) is the normalization of the algebraic area estimate for the singleton family.
By that estimate the integral of \(|\log|P|-\log c_P|\) over the disk is \(O(m+1)\).
The integral of \(|\log|p||\) has the same bound by the uniform integral bound for each log distance to a point in this bounded disk.
Therefore \(H\) has absolute value at most \(C(m+1)\) throughout the original chart disk by harmonic mean on disks of a fixed sufficiently small radius.
On any subdisk there, the mean deficit of \(\log|p|\) from its log supremum is bounded by \(C\deg p\) by the [polynomial deficit estimate](Yin_C_F0449_v1.md#transfer), invariant under rescaling.
Adding the oscillation of \(H\) proves the last assertion of the sampling statement.
For vector values choose a complex linear functional of dual norm one attaining the norm at a maximizing point on the closed subdisk and apply the scalar estimate.
The vector deficit is bounded above by the scalar deficit.

Apply now the [successive submean contractions](Yin_C_F0469_v1.md#proof).
For a scalar function meeting the premise in (1), a fraction at least \(\delta/2\) of the sampled radii have at least area fraction \(\delta/2\) passing in their annulus.
Writing \(M(s)=\sup_{(s/r)D}(\log|P|-B)^+\), each such radius satisfies
\[
                           M(R)\le(1-\delta/6)M(4R) .
\]
Indeed submean on the disk of radius \(3R\) about any point within \(R\) uses the full annulus and is contained in the disk of radius \(4R\).
At the largest passing radius the passing area is at least a \(3\delta/32\) fraction of the latter disk.
The subdisk bound just proved gives \(M(4R)\le C_\delta(m+1)\) there, unless the function vanishes identically, in which case (1) holds anyway.
There are at least a fixed positive multiple of \(\log n\) contractions and adjacent sampled radii have ratio four.
This proves (1) down to \(2D\).
Apply it to linear functionals as above for any vector norm.
With \(m\le C_1 n\), any fixed positive lower bound on failure probability in (2) contradicts (1) for large \(n\), since \(n^{1-c}=o(g)\).

<a id="test"></a>
## Sampling the two sides separately

Put \(D_a=n^{\gamma(1-a/L)}D\) and use the sets of labels
\[
                   G_a=\{\|P\|_{D_a}\le e^{B+a g/L}\|Q\|_{D_{L-a}}\}
                     \qquad (0\le a\le L),
\]
suppressing object and label indices.
These increase, with the endpoints in (3).
Fix a witness and a step \(a<L\).
Use two draws, one \(z_P\) from the annulus law based at \(D_{a+1}\) with enlargement \(D_a\), the other \(z_Q\) based at \(D_{L-a}\) with enlargement \(D_{L-a-1}\).
The exponent in both is \(\gamma/L\).
For a numerical witness take the single point twice.
By (2) for each label, except with probability tending to zero uniformly,
\[
 \begin{split}
     e^{-g/(8L)}\|P\|_{D_{a+1}}&\le \|P(z_P)\|\le \|P\|_{D_a},\\
     e^{-g/(8L)}\|Q\|_{D_{L-a}}&\le \|Q(z_Q)\|\le \|Q\|_{D_{L-a-1}} .
 \end{split}
\]
Form the polynomials to be compared at the two sample lists,
\[
         P'=\|P(z_P)\|^2,\qquad
         Q'=v\|Q(z_Q)\|^2+w,\qquad v=e^{2B+(2a+1)g/L}.
\]
The positive numbers \(v,w\) are two additional real variables.
The squared Hilbert norms are real polynomials of degree at most \(2D_0\), by using real and imaginary parts in orthonormal coordinates or a fixed Gram form.
Thus the total number of real variables is \(2d+2\) and the degree at most \(2D_0+1\).

For a label in \(G_a\), on the displayed sampling event \(P'\le e^{-3g/(4L)}Q'\) and \(Q'>0\).
For a label outside \(G_{a+1}\) on the same event,
\[
           P'\ge e^{-g/(4L)}\|P\|_{D_{a+1}}^2>0,\qquad
           v\|Q(z_Q)\|^2\le e^{-3g/(4L)}P'.
\]
Choose \(w>0\) at most \(e^{-g/L}\) times the least of the positive lower bounds for \(P'\) here over all such labels and objects, or one if there are none.
This is possible before making the draws, by finiteness at each size.
It allows both functions to vanish identically for other labels without a tie at zero in the comparison.
For large \(n\) this verifies both required comparisons (1) of the word count with its stated failure allowance.
The dimension condition there follows on taking \(c_1\) sufficiently small since \(d,D_0\ge1\).
This proves the count and its marked consequence.

## Current assessment

[Selected decision](#decision-sheets-reviewed)

## Assessment history

### Decision sheets-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:42 |
| status | open |
| reason | Local removal of the zeros gives the initial log deficit uniformly on subdisks. Two annulus samples implement the comparison for arbitrary relative heights and zero denominators. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sampling](#statement) | Common power loss for arbitrary subdisks and arbitrary norms on regular sheets. |
| argument | [Subdisk estimates](#deficit) | Zero count, harmonic remainder and submean contractions. |
| support | [Comparison count](#comparison) | Independent radii, variable scale, numerical tests and disjoint marked objects. |
| support | [Two samples](#test) | Growth comparisons and the positive constant resolving simultaneous zeros. |
| dependency | [Algebraic area estimate](Yin_C_F0423_v1.md#statement) | Uniform log integral with arbitrary coefficients on a fixed chart. |
| dependency | [Annulus law](Yin_C_F0469_v1.md#statement) | Law on the concentric annuli. |
| dependency | [Objects and labels](Yin_C_F0491_v1.md#statement) | Polynomial comparison hypotheses and word fraction bound. |
| dependency | [Independent marking hypotheses](Yin_C_F0491_v1.md#marks) | Marking probabilities, object counts and disjoint collection estimate. |
| dependency | [Sheet proposal](../ledger/Yin_L_F0080_v13.md#sheets) | Provenance of the starting harmonic estimate only. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended spectral-parameter problem. |
| dependency | [Multiplication matrices](Yin_C_F0423_v1.md#basis) | Degree and denominator bounds for the field multiplication matrices. |
| dependency | [Evaluation identity](Yin_C_F0423_v1.md#curve) | Holomorphic sheets and product identity for the field norm. |
| dependency | [Polynomial deficit estimate](Yin_C_F0449_v1.md#transfer) | Subdisk log deficit for an ordinary polynomial. |
| dependency | [Successive submean contractions](Yin_C_F0469_v1.md#proof) | Contractions for positive parts of log moduli. |

### Decision sheets-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:48 |
| status | proved |
| reason | Zero removal and the harmonic mean bound control all subdisks in regular charts. The two sampling lists give the required polynomial comparison with no restriction on scale. Independent inspection confirms the reductions to the separately reviewed count. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sampling](#statement) | Common power loss for arbitrary subdisks and arbitrary norms on regular sheets. |
| argument | [Subdisk estimates](#deficit) | Zero count, harmonic remainder and submean contractions. |
| support | [Comparison count](#comparison) | Independent radii, variable scale, numerical tests and disjoint marked objects. |
| support | [Two samples](#test) | Growth comparisons and the positive constant resolving simultaneous zeros. |
| dependency | [Algebraic area estimate](Yin_C_F0423_v1.md#statement) | Uniform log integral with arbitrary coefficients on a fixed chart. |
| dependency | [Annulus law](Yin_C_F0469_v1.md#statement) | Law on the concentric annuli. |
| dependency | [Objects and labels](Yin_C_F0491_v1.md#statement) | Polynomial comparison hypotheses and word fraction bound. |
| dependency | [Independent marking hypotheses](Yin_C_F0491_v1.md#marks) | Marking probabilities, object counts and disjoint collection estimate. |
| dependency | [Sheet proposal](../ledger/Yin_L_F0080_v13.md#sheets) | Provenance of the starting harmonic estimate only. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended spectral-parameter problem. |
| dependency | [Multiplication matrices](Yin_C_F0423_v1.md#basis) | Degree and denominator bounds for the field multiplication matrices. |
| dependency | [Evaluation identity](Yin_C_F0423_v1.md#curve) | Holomorphic sheets and product identity for the field norm. |
| dependency | [Polynomial deficit estimate](Yin_C_F0449_v1.md#transfer) | Subdisk log deficit for an ordinary polynomial. |
| dependency | [Successive submean contractions](Yin_C_F0469_v1.md#proof) | Contractions for positive parts of log moduli. |
| review | [Independent review](../audits/reviews/Yin_R_F0496_v1.md#finding) | All chart, degree and zero cases, polynomial description and application of the counting lemma. |
