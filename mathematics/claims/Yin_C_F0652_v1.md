---
author: Yin
---

# Arbitrary repetitions with marked letters in the denominator

<a id="statement"></a>
## Weak convergence under the two joint tests

In [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take
\[
             M_z=\begin{pmatrix}D_{\rm out}-z&C\\ B&Q\end{pmatrix},
                      \qquad R=D_{\rm out}-C Q^\dagger B .
\]
Use the [joint flag and array conventions](Yin_C_F0647_v1.md#statement), including (L-off), (D-trunc), arbitrary couplings across sizes and injectivity of \(Q(s)\) at the free standard semicirculars.
Allow every variable of the numerator to occur in \(Q\).
Use either set of hypotheses below for the prescribed letters and phase separation.

* Take the [moving kernel conditions](Yin_C_F0649_v1.md#inside), including their option of a smaller list of noisy types with the indicated action on each marked coefficient.
  In particular it suffices that every strict factor of the physical pencil there carry noise and that its types satisfy the pairwise separation condition including each type with itself.
* Take the [local conditions on both kernels](Yin_C_F0649_v1.md#stable), including the middle rank condition for the selected letters and pairwise separation on the nonconstant types alone.
  In this case multiply the convergence errors by the indicator of the sizes satisfying (38) there, for any fixed positive site fraction \(\beta\).
  The qualifying sites need not coincide for the different letters.

Then for arbitrary fixed multiplicities, almost surely
\[
               \mu_{R(W)}\Longrightarrow
                   \mu^{\rm Br}_{D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)}.    \tag{1}
\]
Use eigenvalue weights \(1/(mn)\) for output order \(m\), normalized free channel trace and the affiliated inverse.
In the second case the assertion is along the indicated sizes.
There is no requirement of [a prescribed frame](Yin_C_F0647_v1.md#frames) or [a lower bound on singular value ratios](Yin_C_F0648_v1.md#exterior).

Here and in [the theorem with marks outside the denominator](Yin_C_F0650_v1.md#statement), the expected integrals of bounded continuous tests converge as well.
The centered potentials converge almost surely in every finite local \(L^v\), \(v\ge1\), and the disk norm errors converge to zero in every positive finite moment.
Center each logarithmic potential by its mean on the unit disk.
Any size indicator multiplies the differences before taking expectations, with no division by the probability of that event.

<a id="argument"></a>
## Using the same derivative list

Use the [fixed rank cutoff](Yin_C_F0639_v1.md#statement) and take the finite polynomial list for [the trace power test (13)](Yin_C_F0650_v1.md#trace) at that rank.
The coefficients are fixed complex numbers.
In particular they do not depend on any of the colors used for the different primary sites or for the secondary tests.
The two versions give [the polynomial estimate (35)](Yin_C_F0648_v1.md#polynomials) and [the reversal of the restricted endpoint](Yin_C_F0649_v1.md#dual), on the respective sizes and with the initial oblique inverse of each version.
They give (4) of the trace power test with \(H=\exp(210 n/(\log n)^6)\) off vanishing area, almost surely on bounded disks simultaneously on the regular sheets.

In the first case [the square projection slots](Yin_C_F0649_v1.md#slots) give the projected inverse with either the one-sided or the two-sided exclusions there.
The one-sided exclusions change the rank by \(o(n)\) and give the same completed inverse on further common compression off both kernel images.
In the second case [the smaller bordered equations](Yin_C_F0649_v1.md#restriction) give the original oblique inverse.
Thus in both cases [the rank calculation](Yin_C_F0647_v1.md#probes) gives initial nullity \(o(n)\) for single-copy dimensions of order \(n\), as required by (12) of the trace power test.
For the empty list use the empty determinant maximum.
All these statements hold after the indicated fixed channel changes since the rank proof uses only the strict diagonal factors and the upper triangular order.

The [application to the arrays](Yin_C_F0650_v1.md#arrays) now applies unchanged.
Sum the discarded spaces for the finite derivative list, the original exclusions and the fixed cutoff.
On the final complement (13) bounds the logarithm of the maximum by \(O(n/(\log n)^6)\) on the retained sets, using the original uncompressed probe norms throughout the induction.
The [joint determinant comparison](Yin_C_F0628_v1.md#statement) then gives (1).
The implication from the area estimate uses only deterministic centered bounds on each path, so it remains valid on the selected sizes even if those sizes depend on the sample.
The [centered kernel estimate](Yin_C_F0510_v1.md#centering) gives the assertions about potentials, with a deterministic bound for each of the disk norms.
Bounded convergence gives the expectations and the moment statements, including with the indicator.

<a id="example"></a>
## A separated example with neither column criterion

Here is a version of [the varying line in the multiplicity space](Yin_C_F0648_v1.md#moving) where the exceptional subspace has dimension one.
Let \(S=\mathbb C e_1\) on the physical sites and \(D_n'=\exp(n^2)\).
Use independent Hermitian matrices \(W_1,W_2,A=W_3\) at each size as follows.

* Take \(W_1\) normalized GUE on \(S^\perp\) with entry variance \(1/n\) there, and zero first diagonal.
  Each strict upper meeting \(S\) is independently zero except with probability \(n^{-6}\), when it is a fair sign times \(n^{5/2}\).
* Use normalized GUE matrices for \(W_2,A\) with just the first diagonals replaced by \(1/D_n'\) and zero respectively.

Set \(Y=W_2+A\) and use
\[
    Q=\begin{pmatrix}W_1&Y\\ 0&W_1\end{pmatrix},\qquad
    B=\begin{pmatrix}I&-A\\0&0\end{pmatrix},\qquad
    C=\begin{pmatrix}0&-A\\0&-I\end{pmatrix},\qquad
    D_{\rm out}= I_2\otimes A .
\]
The mean and second moment of each exceptional strict upper are zero and \(1/n\), respectively.
They occupy \(O(n)\) positions, so (L-off) holds, and (D-trunc) holds by the diagonal choices.
The free denominator is injective by triangularity and its affiliated inverse is upper triangular.
Consequently the free output is \(I_2\otimes s_3\).

In the order denominator one, output one, output two, denominator two the numerator is
\[
        \begin{pmatrix}
             W_1&I&-A&Y\\
             0&A-z&0&-A\\
             0&0&A-z&-I\\
             0&0&0&W_1
        \end{pmatrix}.
\]
Thus all the strict factors of the physical pencil including the added copies of \(Q^*\) carry noise.
All the sign tests hold because each active coefficient on the diagonal has circular strict uppers outside the first site.
The sole nonconstant type \(A-z\) occurs twice.
Its only active letter is in \(Q\), and its coefficient in the full middle pencil has rank three since the first three rows restricted to the last three columns of that coefficient are independent.
The sum of its diagonal ranks is two.
Thus the rank condition of the second version fails, whereas the first version applies.

Almost surely eventually \(\ker W_1=S\) since any nonzero exceptional upper has summable probability after the union over its row and the complementary GUE is invertible almost surely.
The compression of \(Y\) to \(S\) is \(1/D_n'\).
Hence \(\ker Q=S\oplus0\) and \(\ker Q^*=0\oplus S\).
For a right hand side \((v,0)\), solve \(W_1 b=0,\ W_1 a+Y b=v\).
Projection onto \(S\) forces \(b=D_n'\pi_S v\), and the first unknown can then be solved in \(S^\perp\).
This verifies the lower left block of \(Q^\dagger\), including when \(Y\) couples \(S\) to the other sites.
In particular
\[
       R=I_2\otimes A+D_n'\binom{A}{I}\pi_S(I,-A).
\]
In the basis with columns \(\binom{I}{0},\binom{A}{I}\) this is block lower triangular with both diagonal entries \(A\), giving a direct spectral check.

Use [the common unit construction](Yin_C_F0628_v1.md#units) with substitution \(W_1=1,W_2=A=0\).
On the two consecutive nonconstant coordinates each normalized generator on either side has a scalar two-by-two submatrix.
This follows directly from triangularity, the zero entry between the two output copies and the identical diagonal tuples.
Taking words and the selector polynomials preserves this property, with the active selector equal to identity on these two coordinates.
There is just one channel on that type.
The additional change for the coefficient of \(A\) is identity on the two copies there.
Thus the basis changes can be taken upper triangular with identity submatrix on these consecutive coordinates, even with the constant types also selected.
The first site belongs to the omitted interval eventually.
The projections of both kernel images on \(O_1\) vanish.
As in the varying line calculation, any extra first denominator source arising from the changes of coordinates is supported off \(S\) and has no effect on the output.
The second denominator solution of an active source is supported in \(S\), so any term from it in the extraction disappears on \(O_1\).

Write \(\iota\) for the inclusion from the ordinary sites \(O_1\), \(H_0=(A-z)^{-1}\), \(H_1=\iota^*H_0\iota\), \(H_2=\iota^*H_0\pi_S H_0\iota\).
The initial active inverse is therefore
\[
                 \mathcal B=I_2\otimes H_1-
                      D_n'\binom{z}{1}(1,-z)\otimes H_2 .
\]
Indeed \((I,-A)(I_2\otimes H_0)\binom{A}{I}=0\) and \(A H_0=I+zH_0\).
On fixed compact disks off the real axis \(\|H_1\|,\|H_2\|\) are bounded and \(\|H_2\|\) is bounded below by a positive constant eventually almost surely.
The net and resolvent estimates in the varying line calculation apply with a single omitted axis \(S\).
Replacing one diagonal by zero preserves the uniform norm estimate since its Gaussian value tends to zero almost surely.
The tested rectangular matrices between an omitted set and its complement have unchanged laws.
In particular both \(\|\iota^*H_0 e_1\|\) and \(\|e_1^{\mathsf T}H_0\iota\|\) have the stated lower bound.

For \(v=(1,0)^{\mathsf T}\), the matrix \(\mathcal B(v\otimes I)\) has Hilbert–Schmidt norm at least \(cD_n'\) and third singular value bounded by \(\|H_1\|\), since \(H_2\) has rank one.
Thus (23) of the exterior criterion fails.
For any bounded list of unit \(v\)'s fixed across levels, the points with \(|(1,-z)v|<e^{-n}\) for some list member cost \(O(e^{-2n})\) area on the disk.
Indeed any such member must have second component bounded away from zero there.
Every remaining normalized vectorization of \(\mathcal B(v\otimes I)\) is within \(e^{-n^2/2}\) of the line of the vectorized matrix \(\binom{z}{1}\otimes H_2\).
Consequently any two have least stretch at most \(2 e^{-n^2/2}\), and so do the normalized metric columns by equality of Gramians.
This excludes (5) of the frame criterion even allowing lists chosen after the full sample, for these bases.
The example distinguishes sufficient tests for this given flag.
It does not assert failure of every possible change of realization or of level-dependent polynomial tests.

## Current assessment

[Selected decision](#decision-marks-reviewed)

## Assessment history

### Decision marks-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:21 |
| status | open |
| reason | Applying the deterministic derivative implication to the two denominator versions removes their extra column assumptions. The one-site example tests the distinction. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Repetitions with the marked letters in the denominator](#statement) | Both sufficient conditions, the meaning on selected sizes and the centered and mean assertions. |
| argument | [Common derivative list](#argument) | Transfer through the trace power test, rank comparison and centered kernel. |
| support | [Example](#example) | A two-copy realization missing both column criteria in the specified bases, with the marked letter occurring in the denominator. |
| support | [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Convergence on actual singular samples. |
| dependency | [joint flag and array conventions](Yin_C_F0647_v1.md#statement) | Array and free hypotheses, the flag and the ordered separation tests. |
| dependency | [moving kernel conditions](Yin_C_F0649_v1.md#inside) | Full and reduced sets of factors with moving kernels. |
| dependency | [local conditions on both kernels](Yin_C_F0649_v1.md#stable) | Rank and kernel conditions (38) with their indicator convention. |
| dependency | [a prescribed frame](Yin_C_F0647_v1.md#frames) | Frame condition (5) dispensed with here and tested on the example. |
| dependency | [a lower bound on singular value ratios](Yin_C_F0648_v1.md#exterior) | Condition (23) and the singular value ratio in the example. |
| dependency | [the theorem with marks outside the denominator](Yin_C_F0650_v1.md#statement) | Outside marks for the additional mean and centered assertions. |
| dependency | [fixed rank cutoff](Yin_C_F0639_v1.md#statement) | Initial choice of rank and stability under further common compressions. |
| dependency | [the trace power test (13)](Yin_C_F0650_v1.md#trace) | Deterministic bound for the joint determinant with repeated types. |
| dependency | [the polynomial estimate (35)](Yin_C_F0648_v1.md#polynomials) | Fixed initial probe polynomials and the relative first derivative. |
| dependency | [the reversal of the restricted endpoint](Yin_C_F0649_v1.md#dual) | Availability of both endpoints in the two versions. |
| dependency | [the square projection slots](Yin_C_F0649_v1.md#slots) | Oblique projections at the actual sample and rank after compression. |
| dependency | [the smaller bordered equations](Yin_C_F0649_v1.md#restriction) | Original oblique inverse with the local kernel restrictions. |
| dependency | [the rank calculation](Yin_C_F0647_v1.md#probes) | Small nullity of the initial inverse on nonconstant positions. |
| dependency | [application to the arrays](Yin_C_F0650_v1.md#arrays) | Taking the common space for the finite polynomial list and using the comparison. |
| dependency | [joint determinant comparison](Yin_C_F0628_v1.md#statement) | Weak convergence from the joint maximum. |
| dependency | [centered kernel estimate](Yin_C_F0510_v1.md#centering) | Continuity and boundedness in local powers of the centered potentials. |
| dependency | [the varying line in the multiplicity space](Yin_C_F0648_v1.md#moving) | Realization, active coordinates and rectangular Gaussian estimates adapted to one axis. |
| dependency | [the common unit construction](Yin_C_F0628_v1.md#units) | Admissible triangular changes on the repeated and constant types. |

### Decision marks-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:33 |
| status | proved |
| reason | The initial inverse meets the nullity and compression tests and the derivative list is fixed before the marked colors change. The independent review verifies both transfers, the mean and centered assertions and the failure of both earlier column tests in the given example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Repetitions with the marked letters in the denominator](#statement) | Both sufficient conditions, the meaning on selected sizes and the centered and mean assertions. |
| argument | [Common derivative list](#argument) | Transfer through the trace power test, rank comparison and centered kernel. |
| support | [Example](#example) | A two-copy realization missing both column criteria in the specified bases, with the marked letter occurring in the denominator. |
| support | [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Convergence on actual singular samples. |
| dependency | [joint flag and array conventions](Yin_C_F0647_v1.md#statement) | Array and free hypotheses, the flag and the ordered separation tests. |
| dependency | [moving kernel conditions](Yin_C_F0649_v1.md#inside) | Full and reduced sets of factors with moving kernels. |
| dependency | [local conditions on both kernels](Yin_C_F0649_v1.md#stable) | Rank and kernel conditions (38) with their indicator convention. |
| dependency | [a prescribed frame](Yin_C_F0647_v1.md#frames) | Frame condition (5) dispensed with here and tested on the example. |
| dependency | [a lower bound on singular value ratios](Yin_C_F0648_v1.md#exterior) | Condition (23) and the singular value ratio in the example. |
| dependency | [the theorem with marks outside the denominator](Yin_C_F0650_v1.md#statement) | Outside marks for the additional mean and centered assertions. |
| dependency | [fixed rank cutoff](Yin_C_F0639_v1.md#statement) | Initial choice of rank and stability under further common compressions. |
| dependency | [the trace power test (13)](Yin_C_F0650_v1.md#trace) | Deterministic bound for the joint determinant with repeated types. |
| dependency | [the polynomial estimate (35)](Yin_C_F0648_v1.md#polynomials) | Fixed initial probe polynomials and the relative first derivative. |
| dependency | [the reversal of the restricted endpoint](Yin_C_F0649_v1.md#dual) | Availability of both endpoints in the two versions. |
| dependency | [the square projection slots](Yin_C_F0649_v1.md#slots) | Oblique projections at the actual sample and rank after compression. |
| dependency | [the smaller bordered equations](Yin_C_F0649_v1.md#restriction) | Original oblique inverse with the local kernel restrictions. |
| dependency | [the rank calculation](Yin_C_F0647_v1.md#probes) | Small nullity of the initial inverse on nonconstant positions. |
| dependency | [application to the arrays](Yin_C_F0650_v1.md#arrays) | Taking the common space for the finite polynomial list and using the comparison. |
| dependency | [joint determinant comparison](Yin_C_F0628_v1.md#statement) | Weak convergence from the joint maximum. |
| dependency | [centered kernel estimate](Yin_C_F0510_v1.md#centering) | Continuity and boundedness in local powers of the centered potentials. |
| dependency | [the varying line in the multiplicity space](Yin_C_F0648_v1.md#moving) | Realization, active coordinates and rectangular Gaussian estimates adapted to one axis. |
| dependency | [the common unit construction](Yin_C_F0628_v1.md#units) | Admissible triangular changes on the repeated and constant types. |
| review | [Independent review](../audits/reviews/Yin_R_F0656_v1.md#finding) | Independent review of convergence for every fixed multiplicity under the two denominator tests and the one-site example. |
