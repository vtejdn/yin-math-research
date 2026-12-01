---
author: Yin
---

# Constant smallest singular values for tall arrays of Hermitian Wigner blocks

<a id="statement"></a>
## A tall affine matrix and its accretive quadratic Schur complement

Fix \(k>\ell\ge1\) and fixed complex \(k\)-by-\(\ell\) matrices \(A_1,\ldots,A_g\).
Assume
\[
  \dim_{\mathbb C}\operatorname{span}\{A_1u,\ldots,A_gu\}\ \ge\ \ell+1
                 \quad\text{for every }0\ne u\in\mathbb C^\ell .       \tag{1}
\]
In each size let \(W_{c,N}\) be independent original Hermitian Wigner matrices with arbitrary fixed centered unit-second-absolute-moment complex upper laws, and original independent centered real finite-second-moment diagonals at the \(N^{-1/2}\) normalization.
Real and imaginary upper coordinates may be dependent, supported on any single line, or atomic.
Let \(F_N\) be any fixed \(kN\)-by-\(\ell N\) complex matrix or any such random matrix independent of the Wigner input at that size, with no bound on its norm.
Write \(V_N=F_N+\sum_c A_c\otimes W_{c,N}\).
There exist \(c_0,c_1,C,\delta_0>0\), depending on the fixed upper laws, coefficients and dimensions, such that uniformly in these shifts and all sufficiently large \(N\),
\[
 \Pr\left\{\min_{R\subset[N],\, |R|\le\delta_0N}
       s_{\min}\big(V_N[R^c,[N]]\big)<c_0\ \middle|\ F_N\right\}
                                                  \le C e^{-c_1N}.     \tag{2}
\]
Deletion of a physical output site removes its \(k\) rows and retains every one of the \(\ell N\) input columns.
Here \(s_{\min}\) takes the infimum over the whole complex unit column space, also when the raw upper law is real or supported on a single complex line.
The same \(c_0\) applies simultaneously after all allowed output deletions, including a set selected using the entire observed matrix.
In particular this simultaneous floor holds eventually almost surely under every coupling across dimensions.
The positive rectangular coefficient frame \(\min_{u,v}\sum_c|v^*A_cu|^2>0\), with unit complex directions, is sufficient; (1) also permits a zero frame.

For the free logarithmic conclusion take \(F_N=D\otimes I_N\) with \(D\) any fixed complex \(k\)-by-\(\ell\) matrix and \(V=D+\sum_c A_c s_c\) its free evaluation.
Let \(J\) be an invertible complex \(k\)-square matrix with \(\operatorname{Re}(e^{i\theta}J^{-1})\ge\gamma I_k\) for some \(\gamma>0\), where \(\operatorname{Re}A=(A+A^*)/2\).
Use the same original colors or further independent original Wigner colors \(U_j\) in the \(\ell\)-channel bottom pencil
\[
       B_N=B_0+i e^{-i\theta}\sum_j H_j\otimes U_{j,N},
          \qquad H_j=H_j^*,\qquad
          \operatorname{Re}(e^{i\theta}B_0)\le b I_\ell
                                   \quad\text{with }b<\gamma c_0^2.
\]
Let \(B\) use the same free colors wherever a finite input is repeated.
Then at every coupling the ordinary normalized logarithmic determinants of
\[
          S_N=B_N-V_N^*(J^{-1}\otimes I_N)V_N,\qquad
          T_N=\begin{pmatrix}J\otimes I_N&V_N\\ V_N^*&B_N\end{pmatrix}
\]
converge almost surely through all sizes to their free logarithms with normalization \(\ell N\) and \((k+\ell)N\), respectively.
The fixed shift of a prescribed spectral parameter into \(B_0\) is allowed within the displayed real-part range.
In particular for \(J>0\) the positive Gram \(V_N^*J^{-1}V_N\) has eventual uniform lower bound \(c_0^2/\|J\|\) under every coupling, also on the original raw axial or atomic laws.
The square affine pencil may have identically zero coefficient frame, including when its lower block uses some of the very same colors as the rectangular part.

<a id="argument"></a>
<a id="projection"></a>
## A cross rectangle independent of the eliminated columns

Order by physical site, suppressing the fixed unitary permutations of rows and columns.
Put \(r=\ell+1\).
By compactness, (1) gives a \(\kappa>0\) such that the \(r\)-th largest eigenvalue of \(\sum_c A_c uu^* A_c^*\) is at least \(\kappa\) for every unit \(u\in\mathbb C^\ell\).
Consequently for any \(Q\ge0\) of trace one the \(r\)-th eigenvalue of \(\sum_c A_c Q A_c^*\) is at least \(\kappa/\ell\).
Indeed \(Q\ge uu^*/\ell\) for a top unit eigenvector of \(Q\).

Condition on \(F_N\).
In a deterministic partition into \(M\) almost equal nonempty physical parts, take one part \(J_0\) and put \(I=J_0^c\).
The fixed number \(M\) will be chosen sufficiently large below.
Write \(L_N=V_N-F_N\).
For a predetermined subset \(S\subset I\) with \(|S|\le\delta N\), restrict to output sites \(I'=I\setminus S\).
In their \(k|I'|\)-dimensional range let \(P_S\) project off both \(\operatorname{ran} V_N[I',I]\) and \(\operatorname{ran} F_N[I',J_0]\).
These removed spaces have total dimension at most \(\ell|I|+\ell|J_0|=\ell N\), regardless of the shift norm.
Conditional on the full \(I\)-by-\(I\) physical input blocks, \(P_S\) is fixed and is independent of \(L_N[I',J_0]\); the latter uses one coordinate or its conjugate on each distinct cross pair and color.
For any full vector \(f\),
\[
   \|V_N f\|\ \ge\ \|P_S(V_N f)_{I'}\|
                      =\|P_S L_N[I',J_0] f_{J_0}\| .                 \tag{3}
\]
This eliminates even the off-site deterministic shift on the cross rectangle.

Fix a unit complex \(g=(g_j)_{j\in J_0}\), with \(g_j\in\mathbb C^\ell\).
In unnormalized raw coordinates the linear map to one retained physical site is
\((z_{cj})\mapsto\sum_{c,j} A_c g_j z_{cj}\).
Its product with its adjoint is \(\sum_c A_c Q A_c^*\) with \(Q=\sum_jg_jg_j^*\).
Different retained sites have disjoint raw variables, so the stacked map has at least \(r|I'|\) complex singular values \(\ge\sqrt{\kappa/\ell}\).
Applying \(P_S\) on the output removes at most \(\ell N\) of these singular directions, by the variational principle.
Choose preliminary constant bounds on \(M^{-1}\) and \(\delta\) so that \(r(|J_0|+|S|)\le N/2\) for all sufficiently large sizes.
At least \(N/2\) such singular values then remain since \(r-\ell=1\).
The [true supported-coordinate projection theorem](Yin_C_F0367_v7.md#support) restricts to the actual product of the one- or two-dimensional real supports, preserving a fixed fraction of this count and floor, and gives constants \(a,c>0\) with
\[
 \Pr\bigl\{\|P_S L_N[I',J_0]g\|<a\ \big|\ F_N,W[I,I]\bigr\}
                                  \le C e^{-cN}.                      \tag{4}
\]
The ambient factor \(N^{-1/2}\) cancels the projected \(\sqrt N\) scale.
Every upper or conjugate law belongs to the same fixed finite list; their real components are sampled together.
The constants can be fixed independently of \(M,\delta\) once their preliminary small upper bounds on \(M^{-1},\delta\) hold.
By homogeneity a fixed grid vector of norm between \(1/2\) and \(2\) has the same failure estimate at width \(a/2\).

<a id="rounding"></a>
## Deleting a few costly rows and rounding a complex vector

The following two choices keep the net argument uniform without an operator-norm bound on the untrimmed matrix.
First shrink \(\delta>0\) so that the number of subsets \(S\) of size at most \(\delta N\) is at most \(\exp(cN/8)\) for all large \(N\).
The row energy \(E_i=\|L_N[\{i\},J_0]\|_{\mathrm{HS}}^2\) for \(i\in I\) has conditional expectation \((|J_0|/N)\sum_c\|A_c\|_{\mathrm{HS}}^2\).
These variables are independent across \(I\), even after conditioning as in (4), because the opposite physical rectangle is not included in that conditioning.
Choose a large fixed \(K\) such that \(\Pr\{E_i>K |J_0|/N\}<\delta/8\).
The independent indicator bound gives \(C e^{-c_\delta N}\) probability of more than \(\delta N/2\) such sites.
Removing their actual set ensures
\[
                   \|L_N[I',J_0]\|_{\mathrm{HS}}^2\le K|J_0|.
\]
Take \(\delta_0=\delta/2\).
For any additional prescribed output deletion set \(R\) of size at most \(\delta_0N\), use \(S=(R\cap I)\cup\{i\in I:E_i>K|J_0|/N\}\).
It has size at most \(\delta N\) on the row-count event, and every remaining row lies outside \(R\).
We apply (4) simultaneously to all predetermined \(S\), before selecting these random costly rows or the additional deletions.
There is no independence assumption on \(P_S\) after that selection.

Here is the required deterministic grid step.
On \(\mathbb C^m\) with \(m=\ell |J_0|\), put a mesh of width \(\epsilon/\sqrt{2m}\) on each real and imaginary coordinate and keep all grid points with norms in \([1/2,2]\).
For a unit vector round each real coordinate independently between its two neighboring grid values with mean equal to its true value.
The Euclidean rounding error is at most \(\epsilon<1/2\) and the errors are centered and independent.
For every fixed complex-linear map \(A\), the resulting point \(g'\) therefore satisfies
\[
        \mathbb E\|A(g'-g)\|^2\le (\epsilon^2/m)\|A\|_{\mathrm{HS}}^2 .
\]
This uses both real and imaginary columns of its realification, whose total squared norm is \(2\|A\|_{\mathrm{HS}}^2\).
Hence for the projected cross matrix on the retained rows, some grid rounding has image error at most \(\epsilon\sqrt{K/\ell}\).
Choose \(\epsilon\) small enough to make this less than \(a/4\).
The grid has at most \((C/\epsilon)^{2m}\) points: the disjoint coordinate cubes of its mesh around the retained points lie in a Euclidean ball of radius \(2+\epsilon\), whose \(2m\)-dimensional volume is at most \((C/\sqrt{2m})^{2m}\).
Finally choose \(M\) large so that this entropy is at most \(cN/8\) in logarithm.
Then (4), summed over the grids and all predetermined removal sets, fails with probability at most \(C e^{-cN/2}\) for each block.
The row-energy bound fails with probability at most \(C e^{-c_\delta N}\).
Outside these events every unit \(g\) in the full block domain obeys \(\|P_S L_N[I',J_0]g\|\ge a/4\) for the actual deleted set.
Apply this simultaneously over the fixed \(M\) blocks.
Every unit \(f\) has a block of squared norm at least \(1/M\).
Its projected output on \(I'\subset R^c\) in (3) gives \(c_0=a/(4\sqrt M)>0\) even after all rows of \(R\) have been removed.
The indicator, projection and union bounds were conditional on any independently fixed shift, so this proves (2) in its stated uniform form.
The first Borel--Cantelli lemma gives the full-size almost-sure lower bound under every allowed coupling.

<a id="schur"></a>
## Returning to the square affine pencil

For \(F_N=D\otimes I_N\), weak original polynomial singular-law convergence for \(V_N\), equivalently weak convergence for its Hermitian Gram, follows from the [two-moment selfadjoint matrix-polynomial comparison](Yin_C_F0186_v4.md#statement).
Together with (2) this gives \(V^*V\ge c_0^2 I_\ell\) in the free model, by faithfulness of its finite trace.
Hence both eventually on the original matrices and in the free algebra,
\[
       \operatorname{Re}\big(e^{i\theta}(V^*J^{-1}V-B)\big)
                                      \ \ge\ (\gamma c_0^2-b) I_\ell .
\]
The same strictly positive bound for the real part of an operator and of its adjoint gives lower singular bound \(\gamma c_0^2-b\) and a bounded inverse.
The comparison uses no independence between the Gram factor and the skew-Hermitian noise in \(B_N\).
The singular laws of the fixed matrix polynomial \(S_N\) converge weakly almost surely under each coupling by its Hermitization.
Their positive logarithms have the original [pathwise positive-tail bound](Yin_C_F0186_v4.md#positive-tail): for fixed matrix dimension this also follows by the singular-count sum inequality over its finitely many block entries and their scalar polynomial positive tails.
On the eventual lower floor the negative logarithm is bounded and continuous after one fixed clipping below that floor.
These two controls give ordinary logarithmic convergence of \(S_N\) through all sizes.
Finite elimination and its bounded free unitriangular factors give
\[
  \frac1{(k+\ell)N}\log|\det T_N|
     =\frac{\log|\det J|}{k+\ell}
        +\frac{\ell}{k+\ell}\frac1{\ell N}\log|\det S_N|,
\]
and the same equality for the free logarithms by [bounded determinant multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
This proves the full-sequence statement for the affine pencil.

<a id="example"></a>
## A rank-deficient coefficient frame without a redundant fixed output

For \(k\ge\ell+2\), let \(\iota:\mathbb C^\ell\to\mathbb C^k\) be the inclusion into the first \(\ell\) coordinates.
Take as coefficients \(A_{ij}=(E_{ij}-E_{ji})\iota\) over \(1\le i<j\le k\), omitting zero matrices.
At \(z=\iota u\) their image vectors are \(z_j e_i-z_i e_j\).
For a unit \(u\),
\[
        \sum_{i<j}(A_{ij}u)(A_{ij}u)^*=I_k-\bar z(\bar z)^* .
\]
Thus (1) holds with \(k-1\) available directions and the rectangular frame infimum is zero.
For \(\ell\ge2\) the single deficient output line changes with \(u\), so there is no one fixed redundant output direction to discard.
The quotient noise is carried by original independent Hermitian Wigner colors despite its overlapping occurrences in this tall matrix.
The associated square Schur pencils also have zero coefficient frame since a tested pair of top vectors sees no noise.

The earlier [square physical rectangle theorem](Yin_C_F0194_v17.md#statement) bounds a restricted small-support map and gives a distance average conditional on remaining block distances.
Here the dimensional surplus after projecting away all complementary input sites and the full independent shift yields a constant least value on the entire column space.
For comparison, Tikhomirov's scalar rectangular result assumes the entries of the whole rectangular array are iid and allows an arbitrary deterministic shift under an anti-concentration hypothesis [author's abstract](https://arxiv.org/abs/1409.7975).
The true Hermitian reflection within each Wigner block and simultaneous use of its raw coordinates in several coefficient entries prevent applying that scalar iid result directly.
The proof of (2) uses the separate independent physical cross rectangle and does not use this external result as an input.

## Current assessment
[Selected decision](#decision-tall-wigner-reviewed)

## Assessment history

### Decision tall-wigner-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:54 |
| status | open |
| reason | A dimension surplus on each channel image controls the entire tall original matrix with an exponential exceptional probability and gives full-sequence accretive Schur determinants. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Tall original matrices and square Schur determinants](#statement) | Two original moments, every fixed complex support, uniform independent drift, explicit dimensional hypothesis, exponential least floor and full-size almost-sure square logarithms. |
| argument | [Conditional physical cross projection](#argument) | All actual reflected sites in the eliminated block, independent cross inputs and uniform surviving singular count for each fixed test. |
| support | [Row energy and Euclidean grid](#rounding) | Independent row indicators, simultaneous deletion-set bound, centered complex-coordinate rounding and uniform floor on the whole domain. |
| support | [Ordinary Schur consequence](#schur) | Accretive inverse pivot and shared skew-Hermitian noise, free gap, ordinary true logarithms and both normalizations. |
| support | [Alternating rectangular coefficients](#example) | Point-dependent output line, true zero frame, full uniform dimension surplus and square comparison. |
| dependency | [True supported projection theorem](Yin_C_F0367_v7.md#support) | Original translated small balls for independent line or plane blocks, including the arbitrary complex line restriction. |
| dependency | [Original weak polynomial comparison](Yin_C_F0186_v4.md#statement) | Two-moment matrix Hermitizations and almost-sure polynomial singular measures under every coupling. |
| dependency | [Positive logarithmic tails](Yin_C_F0186_v4.md#positive-tail) | Removing the upper clip for fixed polynomial block entries and their finite matrix amplification. |
| dependency | [Free Schur multiplicativity](../audits/literature/FK52/Yin_U001.md#fk52-u001) | Exact normalized free unitriangular elimination and constant pivot contribution. |

### Decision tall-wigner-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:01 |
| status | proved |
| reason | A reflected physical cross-rectangle retains a strictly positive fraction of directions after eliminating other columns. Randomized rounding and the deletion entropy yield a uniform true smallest singular floor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original model and scope](#statement) | Tall coefficient maps with the stated image-dimension surplus, arbitrary original two-moment upper laws, deterministic or independent drift and adaptive physical output deletions. |
| argument | [Physical comparison](#projection) | Tall coefficient maps with the stated image-dimension surplus, arbitrary original two-moment upper laws, deterministic or independent drift and adaptive physical output deletions. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0389_v8.md#tall-deletions) | Tall coefficient maps with the stated image-dimension surplus, arbitrary original two-moment upper laws, deterministic or independent drift and adaptive physical output deletions. |
