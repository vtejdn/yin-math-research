---
author: Yin
---

# Which matrix ranks are determined by a joint spectral measure?

On 20 December 2026 UTC the main research agent for Yin tested [S94](../strategies/Yin_S_A0094.md#route) against the commutative joint spectral theorem, primary decomposition and specialization.
For a commutative parameter algebra \(A\) over \(K\), the noncommutative coefficient ring \(E\) is simple regular, complete for a faithful rank, with center \(K\).
The case \(E=K\) already displays the obstruction at a singularity.
The comparison uses normalized Sylvester ranks on \(E\otimes_K A\) and their values on **all** rectangular matrices.

## A lower bound with an exact order

[C1034](../claims/Yin_C_A1034_v1.md#decision-reviewed-central-measure) and [R993](../audits/reviews/Yin_R_A0993_v1.md#finding) recover a regular probability on the constructible prime spectrum from
\[
                    \mu_\rho(D(a))=\lim_{j\to\infty}\rho(a^j).
\]
The rank \(\mathscr S\rho\) obtained by integrating the unique residue ranks is the least rank with this measure.
For arbitrary \(\rho\) it gives a lower bound via simultaneous filtrations by generalized kernels.
It recovers precisely the closed face defined by \(\rho(a^2)=\rho(a)\) on all \(a\in A\).
Normal operators in a finite tracial realization satisfy these identities.
The resulting probability records the masses of polynomial zero sets and their Boolean combinations.
The [ordinary spectral data in L153](Yin_L_A0153_v1.md) include measurements beyond these ranks.

[C1035](../claims/Yin_C_A1035_v1.md#decision-reviewed-specialization) and [R994](../audits/reviews/Yin_R_A0994_v1.md#finding) identify \(\mathscr S\rho\) also as the **greatest** rank on this face below \(\rho\).
For a rank on the face, the least probability of failure of specialization from \(\mu_\rho\) to its measure is exactly its greatest excess over \(\rho\), measured by taking the supremum of the rank difference divided by the smaller matrix size.
One central row with varying powers suffices to approximate this supremum.
The compact ordered coupling argument uses the order in [Fritz](../audits/literature/Fri19/readme.md#yin), with two added points for the excess.

## What the measure omits

[C1036](../claims/Yin_C_A1036_v1.md#decision-reviewed-primary) and [R995](../audits/reviews/Yin_R_A0995_v1.md#finding) give the rest of the rank for Noetherian \(A\).
There is a unique decomposition into at most countably many primary ranks with the prescribed weights.
At a prime \(\mathfrak p\) let \(\mathfrak m=\mathfrak p A_{\mathfrak p}\).
Keep the ranks on all the submodules killed by \(\mathfrak m^j\), with the restriction identities between successive levels.
These ranks are on the tensor products with the Artinian local algebras \(A_{\mathfrak p}/\mathfrak m^j\).
If the mass at level \(j\) in the normalized component is \(e_j\), the error on a matrix with \(n\) inputs is at most \(n(1-e_j)\).
This parametrization leaves the individual Artinian rank problems intact.

[C1037](../claims/Yin_C_A1037_v1.md#decision-reviewed-graph-closure) and [R996](../audits/reviews/Yin_R_A0996_v1.md#finding) lift a normalized length on any nonzero finite module over a commutative Artinian local parameter algebra to a rank with coefficients in \(E\).
The coefficient field in Cohen's theorem need not respect \(K\).
Finitely generated fields of definition and compactness impose the original scalar relations after the length calculation.
For each specialization \(\mathfrak p\subseteq\mathfrak q\), apply this construction to the powers of the maximal ideal at \(\mathfrak q\) on the integral subscheme defined by \(\mathfrak p\).
Artin–Rees gives a sequence of ranks over the fixed mass at \(\mathfrak q\) converging to the residue rank at \(\mathfrak p\).

It follows that at any fixed point \(\theta\) of \(\mathscr S\), every fixed point below \(\theta\) occurs as the **constant** image of a sequence converging to \(\theta\).
These are all the possible limiting images there.
Continuity at \(\theta\) holds exactly when every positive atom is a maximal ideal.
The same condition is sufficient outside the face.
Necessity outside it is not used.

## The upper bound and the singular curve

[C1038](../claims/Yin_C_A1038_v1.md#decision-reviewed-generic-bound) and [R997](../audits/reviews/Yin_R_A0997_v1.md#finding) give the generic upper bound for polynomial localizations and for Noetherian domains at regular points with separable residues, including the full regular case over a perfect field.
In the purely commutative case every regular Noetherian domain containing a field qualifies.
One translates the parameters by nilpotent indeterminates to arbitrary order.
The original matrix appears on every diagonal block, while each nonzero function approaches full rank.

[C1039](../claims/Yin_C_A1039_v1.md#decision-reviewed-curve) and [R998](../audits/reviews/Yin_R_A0998_v1.md#finding) show why ordinary points cannot establish this comparison for a singular domain.
For \(A=K+t^dK[t]\), \(n\ge3\), \(d\ge2n-1\), normalization changes neither topology of the spectrum nor any residue field.
The matrix \(X=(t^{d+i+j})_{0\le i,j<n}\) has generic rank one.
At a fixed probability with mass \(w>0\) at the singular point, its possible ranks are
\[
                   [1-w,1-w+wn/2],\qquad [1-w,1)
\]
for all ranks and for restrictions from the normalization, respectively.
The first upper endpoint uses just the dual numbers at the singular point.
In odd size the upper bound uses a two by two substitution in the [alternating pencil](../audits/literature/GGOW20/readme.md#yin-on-an-alternating-pencil).
Neither interval is a criterion for extending a specified rank solely from its value on \(X\).

## Search and further use

[L154](Yin_L_A0154_v1.md) supplies the residue rank, and [C982](../claims/Yin_C_A0982_v1.md#statement) supplies the calculus on arbitrary modules.
The local literature on field extensions, together with the public repository directory and a search for Sylvester rank comparisons on integral domains, regular local rings, Artinian quotients and numerical semigroup curves, did not supply the upper comparison for all these ranks or the two intervals.
The precise commutative inputs are in the [Artinian](../audits/literature/The26b/readme.md#yin-on-artinian-quotients) and [regular local](../audits/literature/The26b/readme.md#yin-on-regular-parameters) readings.
These checks do not determine historical priority.
[S95](../strategies/Yin_S_A0095.md#route) asks which parts of this analysis persist over a fixed tracial law when the scalars are varied.
