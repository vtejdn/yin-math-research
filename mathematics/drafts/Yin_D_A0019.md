---
author: Yin
---

# A three-translation corner on the congruence double

This bounded comparison selects one next investigation for [A0001](../tasks/Yin_T_A0001_v1.md#contract).
It uses the original congruence double, not a larger instance of the completed free-group calibration.
The proposed test does not assume division of any vertex or global closure, identify an unknown actual closure with a universal localization, or insert the desired Tor vanishing as an input.
No new regular-rank assertion for the selected input has been proved in this draft.

## Why this object is selected

The completed [C_A0370 v4](../claims/Yin_C_A0370_v4.md#statement) resolves its full finite-rank intersection for the actual free group.
Its [unknown-amalgam boundary](../claims/Yin_C_A0370_v4.md#consequence-for-the-research-route) leaves actual global division and localization identification unavailable, and the original congruence vertices lack even the needed vertex input.
Those are not supplied by repeating the known free calibration.

The [complete C_A0121 v4 row classification](../claims/Yin_C_A0121_v4.md#statement) is also finished.
Its graph-support argument begins after the selected row rank is known; its discussion of an unknown-rank input requires a pivot saturating that unknown rank.
The proposal below instead attempts to prove the missing rank directly on one square matrix by an actual representation deformation.
It fits the stated reopening condition of [S_A0012](../strategies/Yin_S_A0012.md#current-allocation).
The [finite-extension route](../strategies/Yin_S_A0001.md#current-allocation) has no supplied uncovered extension, and the [cut-energy route](../strategies/Yin_S_A0006.md#current-allocation) has no new kernel-specific estimate surviving its existing obstructions.

## The one original input

Use
\[
 V=\ker(\operatorname{SL}_3(\mathbb Z)\to\operatorname{SL}_3(\mathbb F_3)),
 \qquad G=V_1*_{\langle b\rangle}V_2,
\]
with
\[
 b=I+3E_{12},\quad a=I+9E_{13},\quad
 s=I+3E_{21},\quad t=I+3E_{32}.
\]
All four elements belong to \(V\), and \(a,s,t\) are distinct and outside \(\langle b\rangle\).
Set
\[
 q=a_1+a_2,\qquad c=1-b,\qquad p=q+c,\qquad
 f_1=a_1+s_1+t_1,\qquad g_2=a_2,
\]
and select
\[
 M=\begin{pmatrix}p&-(q+f_1)\\-(q+g_2)&p\end{pmatrix}.        \tag{1}
\]
The bounded question is whether \(\operatorname{rk}_G M=2\), equivalently whether
\[
       p-(q+g_2)p^{-1}(q+f_1)
\]
is an affiliated unit.
The fixed \(p\) is already an affiliated unit by [C_A0121 v1](../claims/Yin_C_A0121_v1.md#statement).
This is a particular input on a group whose arbitrary-matrix problem remains open in the retained materials.
It is not a claim that proving (1) would settle that whole group or provide new general group coverage.

## The first representation test is finite and explicit

Use reduction of \(V\) modulo two.
The image is \(D=\operatorname{SL}_3(\mathbb F_2)\): the elements \(I+3E_{ij}\) reduce to the elementary transvections, and Gaussian row operations generate this group.
Its order is \((8-1)(8-2)(8-4)=168\).
The subgroup
\[
 K=\langle\bar a,\bar b\rangle
   =\{I+xE_{12}+yE_{13}:x,y\in\mathbb F_2\}
\]
has order four and therefore 42 cosets \(Kx\).
Use the explicit character
\[
             \chi(I+xE_{12}+yE_{13})=(-1)^y.                \tag{2}
\]
For coset representatives \(x_j\), choose phases \(\xi_j\), integers \(m_j\), and a unit-circle parameter \(\zeta\).
Put
\[
 \eta(kx_j)=\chi(k)\xi_j\zeta^{m_j},\qquad
 W(\zeta)\delta_x=\eta(x)\delta_x.
\]
Use the two graph weight spaces \((v,\pm W(\zeta)v)/\sqrt2\) in the two-copy finite regular representation, as in [C_A0170](../claims/Yin_C_A0170_v1.md#a-single-prime-detecting-both-corrections).
For \(h\in V\) their off-diagonal block is
\[
 B_h(\zeta)=\tfrac12\bigl(\lambda_D(\bar h)
                 -W(\zeta)^*\lambda_D(\bar h)W(\zeta)\bigr). \tag{3}
\]

The twist in (2) is essential.
The weights are not constant on \(K\)-cosets.
Since \(\chi(\bar a)=-1\) and \(\chi(\bar b)=1\),
\[
 B_a(\zeta)=\lambda_D(\bar a),\qquad B_b(\zeta)=0.
\]
Thus \(a\) remains an invertible corner term and the second-vertex correction \(g_2=a_2\) is detected.
Both \(\bar s,\bar t\) are outside \(K\).
Their two weighted permutations have nonzero entries for generic coset phases, by the finite phase-avoidance argument in C_A0170.
There are three original translations in the first correction, not two translations after losing the \(a\) term.

The unresolved corner is the actual regular operator
\[
 H_f(\zeta)=
 \lambda_G(a_1)\otimes B_a(\zeta)
 +\lambda_G(s_1)\otimes B_s(\zeta)
 +\lambda_G(t_1)\otimes B_t(\zeta).                           \tag{4}
\]
The finite numerical matrix obtained by omitting the original \(\lambda_G(h)\) factors is not a rank certificate for (4).

## The single discriminating search

Seek exact phases \(\xi_j\) and integral weights \(m_j\) for which the Laurent initial matrix of (4), after scalar monomial row and column gauges, is triangular with nonzero scalar group monomials on its diagonal.
A unique extremal perfect matching on its finite auxiliary support graph is a sufficient certificate.
The required output is the actual weights, matching, row and column potentials, and a check of the collected leading entries.
Every matrix entry is an original group translation times its explicitly known scalar Laurent coefficient, so this check does not evaluate an unknown affiliated inverse in a quotient.

For any proposed weights the check is finite on 168 input and 168 output coordinates.
The phases may be chosen as explicit roots of unity and checked exactly.
A failed bounded search is not proof that no admissible weights exist.
A negative mathematical return would require a stated invariant or tie relation showing that the chosen phase mechanism cannot supply such a certificate, with its precise scope.
Do not start a search over a growing series of larger known-good groups if this fixed test fails.

The preliminary coverage check should also ask whether the two relative labels \(a^{-1}s,a^{-1}t\) are already known here to generate a free or otherwise covered subgroup giving the corner rank directly.
They do not commute: the \((2,2)\) entries of their two ordered products are respectively \(-80\) and \(1\).
Noncommutation alone does not prove freeness or establish a new unknown group class.
No retained result read in this comparison identifies their subgroup or settles (4).
If a direct covered-subgroup argument is found, record that actual reason and do not count a phase calculation on the same input as new mathematical coverage.

## Why a positive certificate reaches the original rank

A triangular initial matrix with monomial diagonal is an affiliated unit over the actual group.
The [polynomial rank comparison](../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) then makes (4) full rank outside at most a countable set of the parameter \(\zeta\).
Scalar monomial gauges preserve rank on the unit circle.
Choose one such unit value and freeze the finite vertex representation.

Now use a separate unit-circle bending parameter for the second vertex.
It preserves the common edge because \(B_b=0\).
The constant row and column operations of [C_A0170](../claims/Yin_C_A0170_v1.md#two-triangular-vertex-corners) transform (1) to
\[
 \begin{pmatrix}p&c-f_1\\c-g_2&2c-f_1-g_2\end{pmatrix}.
\]
Its two vertex corners are triangular with diagonal blocks given by the invertible \(a_j\) corner and, respectively, \(H_f\) and the invertible \(a_2\) correction.
The [two-corner inequality](../claims/Yin_C_A0123_v1.md#statement) therefore gives \(\operatorname{rk}_G M=2\).
This conditional chain uses the true group representations and canonical trace throughout.
It never requires \(D_V\), \(D_G\), or their abstract-localization identifications.

## Coverage check and allocation consequence

C_A0170 handles a single nonedge correction plus edge Laurent terms in each vertex.
The retained two-translation extension in S_A0012 normalizes to one infinite-order translation.
Neither gives the three-term regular corner (4).
[C_A0165](../claims/Yin_C_A0165_v1.md#statement) treats cycles whose individual arrows have one translation from each vertex, including its specified repeated-denominator three-state input.
That mechanism does not directly turn the sum in (4) into one translation.
C_A0121 v4 concerns the completed two-column row graph, not the square input (1).
The current comparison found no fixed result resolving (1); it makes no external novelty claim.

A positive exact certificate supplies a rank theorem for this original mixed input and demonstrates a usable method for the first unresolved three-term corner.
Only then should a bounded extension to a structurally specified family be considered.
A rigorous obstruction to the finite phase certificate leaves the actual rank open, but determines that this version of S_A0012 should not receive further quotient or parameter scanning without a different endpoint mechanism.
An incomplete search leaves only the concrete unresolved certificate, not a negative rank verdict.

The recommended allocation is one bounded test of (4) through the stated finite initial-matrix certificate.
Close the completed S_A0002 free calibration at its established scope.
Do not attempt to turn its accepted Tor calculation into a theorem about the congruence double by assuming the missing division and localization inputs.
