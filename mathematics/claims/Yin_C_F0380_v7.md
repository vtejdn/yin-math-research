---
author: Yin
---

# Critical Wigner determinants for matrix polynomial products with a first factor positive on the contraction cube

<a id="statement"></a>
## Matrix determinants and an affine pencil class

Fix the independent real critical-or-bounded Wigner colors and original finite-second-moment diagonals of the [whole-dyadic comparison](Yin_C_F0380_v6.md#statement).
Let \(A,B\) be fixed formally selfadjoint \(q\)-square matrix polynomials with complex coefficients in selfadjoint indeterminates, where \(q\) is fixed.
Assume \(A(T)\ge0\) whenever the \(T_j=T_j^*\) are operators of norms at most two on a common Hilbert space.
This hypothesis permits a singular first factor and does not require the coefficients to commute.
Write \(P=AB\), \(u_q(z)=(\operatorname{tr}_q\otimes\tau)\log|P(s)-zI|\), where \(\operatorname{tr}_q(I)=1\).
There is a semialgebraic set \(E\subset\mathbb C\setminus\mathbb R\), contained in the zero set of one nonzero real polynomial over the field of the real and imaginary parts of the coefficients, such that at every prescribed nonreal \(z\notin E\),
\[
 {1\over qN}\log|\det(P(W_N)-zI)|\longrightarrow u_q(z)
\]
in probability through all dimensions and almost surely along all dyadics, with full almost-sure limsup equal to \(u_q(z)\) under every size coupling.
The exact set \(E\) used here is the union, over colors with unbounded upper laws, of the nonreal eigenvalues attained by a real vacuum pulse of that color at the free sample with all other colors unchanged.
For algebraic data its membership test uses real quantifier elimination.
The value of the original determinant at centers in \(E\) is left open.

In particular, for *affine* \(A,B\) this gives the [matrix-pencil comparison](../tasks/Yin_T_F0013_v1.md#contract) at these centers for the \(2q\)-square affine coefficient pencil
\[
            \mathcal K_z(x)=\begin{pmatrix} B(x)&I_q\\zI_q&A(x)\end{pmatrix}.
\]
Its ordinary and free normalized log values are half the corresponding product values.
Examples of first factors are \(A(x)=D_0+\sum D_j x_j\) with Hermitian \(D_j\) and \(D_0\ge2\sum |D_j|\), since \(D_j\otimes T_j\ge-2|D_j|\otimes I\) on the cube.
For polynomial factors the same conclusion for the corresponding larger affine pencil uses an identity triangular word pivot and its actual size normalization.

<a id="argument"></a>
## Positivity on the cube and finite index after a pulse

At \(s\) the first factor is nonnegative, so \(A(s)B(s)-zI\) is invertible for nonreal \(z\).
Indeed the nonzero spectrum of \(AB=A^{1/2}(A^{1/2}B)\) agrees with that of the bounded selfadjoint sandwich \(A^{1/2}BA^{1/2}\).
No inverse of \(A\) is used.
Replace just \(s_j\) by \(s_j+tP_\Omega\) for real \(t\), and denote the resulting first and second factors by \(A_t,B_t\).
Telescoping each monomial at its occurrences of this variable gives a rank bound \(r_j<\infty\), independent of \(t\), for \(A_t-A(s)\): every replaced factor is \(I_q\otimes tP_\Omega\) of rank at most \(q\).
Thus the negative index of \(A_t\) is at most \(r_j\).
Writing \(S=|A_t|^{1/2}\), \(J=I-2\mathbf1_{(-\infty,0)}(A_t)\), transfer every nonzero eigenvector of \(A_tB_t\) to \(J(SB_tS)\) as in the [isotropic-subspace proof](Yin_C_F0380_v2.md#argument).
Eigenvectors at distinct eigenvalues in a given open half-plane span a totally isotropic subspace for \(J\); its projection to the negative space is injective.
For each fixed \(t\) there are consequently at most \(r_j\) distinct eigenvalues in each half-plane separately.
This argument also applies with complex matrix coefficients.

Linearize \(P-zI_q\) by splitting every matrix-coefficient word into a chain with \(q\)-square identity auxiliary pivots, as in the [exact word elimination](../ledger/Yin_L_F0058_v2.md#exact-linearization).
Equivalently apply scalar word elimination separately to each scalar entry monomial with its input and output attached to the appropriate two of the \(q\) physical channels.
The finite determinant against the auxiliary unit triangular block is exactly \(\det(P-zI_q)\); the free eliminations are by bounded unit triangular multipliers and a unit triangular pivot, whose unnormalized trace-log contributions vanish.
For affine \(A,B\) column-block exchange followed by elementary elimination leaves diagonal blocks \(I_q,zI_q-AB\), up to a row multiplier of unit determinant modulus.
This proves the stated factor \(1/2\) at size \(2q\) and at the amplified free trace without a nonsingularity assumption on \(A\) or \(B\).

For each color use the vacuum compression \(M(z)\) of the inverse of the resulting affine pencil, with color coefficient \(C_j\).
The [finite Dyson formula and two-sided kernel equivalence](Yin_C_F0380_v5.md#argument) apply with its new fixed channel dimension and Hermitian doubling, also for complex coefficients.
Thus a true free pulse reaches \(z\) exactly when \(\det(I+t C_j M(z))=0\).
The semialgebraic set of triples \((t,\operatorname{Re}z,\operatorname{Im}z)\) over each half-plane now has finite fibers of uniformly bounded size over \(t\).
In a cylindrical cell decomposition starting with \(t\), only sections can occur in the two remaining coordinates for cells in this set.
Its projection to the spectral plane has dimension at most one.
The [quantifier-free sign argument](Yin_C_F0380_v5.md#curve) gives the polynomial container for the finite union over unbounded colors.
For every unbounded color at \(z\notin E\) the reflected pair polynomial \(p_j(t)p_j(-t)\) has no real zero.
If there are no unbounded colors take \(E=\varnothing\).

<a id="base"></a>
## The finite background with a possibly singular free first factor

At cutoff \(K\sqrt N\) use the independent conditional-small reference and the [whole-dyadic norm guards](Yin_C_F0380_v6.md#argument).
For each sufficiently small fixed \(K>0\), on summably good dyadic guards and with probability tending to one through all sizes, all reference colors \(W^0_j\) have norms at most \(2+4K\).
Apply the contraction-cube hypothesis to \(V_j=2W^0_j/(2+4K)\).
On the common norm interval fixed-polynomial telescoping gives \(\|A(W^0)-A(V)\|=O_A(K)\).
Hence \(A_0=A(W^0)\) satisfies \(\|(A_0)_-\|=O_A(K)\); both \(A_0\) and \(B_0=B(W^0)\) remain bounded.
For \(C=(A_0)_+\) the cyclic inverse identity gives
\[
 \|(CB_0-zI)^{-1}\|
 \le |z|^{-1}\big(1+\|C\|\|B_0\|/|\operatorname{Im}z|\big).
\]
Choose fixed \(K\) so small that the norm perturbation \(\|(A_0-C)B_0\|\) times that bound is less than \(1/2\).
This gives a uniform inverse for \(P(W^0)-zI\), and the word-chain polynomials give the corresponding uniform affine inverse.
This proof also works when \(A(s)\) has a kernel of positive trace.

The bounded background input has the free joint trace law on these guards in probability and almost surely along all dyadics.
For each fixed selfadjoint matrix polynomial its weak singular or spectral law follows by the [original weak laws and flag rank transfer](Yin_C_F0380_v3.md#base), also directly by expanding bounded word traces in the fixed channel coordinates.
For additional detail, the [clipped anchored-word bounds](Yin_C_F0380_v6.md#moments) imply convergence of each normalized trace on the guards with polynomially small error probabilities at fixed accuracy: average the squared site errors, use exchangeability and then Markov before applying the dyadic Borel--Cantelli lemma.
Fixed channel coefficients only form finite linear combinations of those scalar traces.
Apply this to \((P(W^0)-zI)^*(P(W^0)-zI)\); the free and guarded finite spectral intervals are compact and separated from zero.
Uniform polynomial approximation to the logarithm on that interval proves convergence of the ordinary base log to \(u_q(z)\).

<a id="return"></a>
## Original-law comparison for the enlarged coefficient space

At a fixed \(z\notin E\), each relevant reflected polynomial is nonzero on the real axis and has constant term one, so its modulus has a positive global minimum or lower bound.
The [growing-word site estimate](Yin_C_F0380_v6.md#moments) applies to the present linearization: the truncated colors are the same, and uniform norm and inverse bounds give a Neumann approximation with degree \(O_H(\log\log N)\) and word coefficient sum \(C^d\), for arbitrary fixed log-power accuracy.
Only the constant channel dimension, hence the constants in the word coefficient sum, has changed.
At a uniform pair the ideal block is \(\det(I+t C_j M)\det(I-t C_j M)\) after diagonalizing the exchange of its two physical sites.
If the linearization has size \(m\), this \(2m\)-dimensional comparison retains a lower singular floor \(c(1+\log(N+3))^{-(2m-1)}\) under the temporary amplitude cap \(\log(N+3)\).
Use the same \(2m+2\) logarithmic site accuracy, the same finite-list fourth-trace estimate, and the same conditional two-stage true return as in the [whole-dyadic restoration proof](Yin_C_F0380_v6.md#return).
An update at a single real symmetric physical edge changes an affine matrix by rank at most \(2m\), also for complex auxiliary coefficients.
Thus the relative-root implication and its conditional small-ball cost remain valid for exactly the original tail laws.
The failure terms \(O(N^{-c})+O(\log^{-4}(N+3))\) besides the global guards sum on the dyadics, and the normalized moderate losses tend to zero.
Finally the [pathwise affine upper bound](../tasks/Yin_T_F0013_v1.md#contract) applies to this exact linearization with its fixed normalization; equivalently the polynomial upper bound follows by undoing the same unit triangular eliminations.
Multiplication by the fixed ratio of affine to physical channel dimensions gives the stated original product comparison.

## Current assessment
[Selected decision](#decision-matrix-cube-reviewed)

## Assessment history

### Decision matrix-cube-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:38 |
| status | open |
| reason | Fixed-rank variation of a matrix polynomial first factor bounds the number of nonreal pulse roots; positivity on the operator cube stabilizes the actual bounded background even with a singular free factor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Matrix product and actual affine pencils](#statement) | Critical-or-bounded original real colors, arbitrary fixed auxiliary dimension, positive-on-cube first factor and each nonreal center outside the exact pulse set. |
| argument | [Finite index and exact curves](#argument) | Complex coefficients, singular free first factor, true finite-rank linearization, both half-planes and finite fibers. |
| support | [Bounded ordinary background](#base) | Cube scaling, uniform singular floor and trace law of the original conditional-small matrix polynomial realization. |
| support | [Original matrix return](#return) | Fixed channels, normalized whole-dyadic original lower comparison and exact affine size conversion. |

### Decision matrix-cube-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:40 |
| status | proved |
| reason | Finite pulse index, cube comparison and exact channel normalization give an original-law determinant theorem for matrix polynomial products and their corresponding affine pencils. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original matrix products and affine pencils](#statement) | Every prescribed nonreal point outside the certified pulse set and all dyadic sizes. |
| argument | [Matrix pulse and geometry](#argument) | Complex matrix coefficients, finite negative index, both half-planes and finite fibers. |
| support | [Singular free first factor](#base) | Uniform actual background inverse and ordinary log without injectivity of the free first factor. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0386_v7.md#matrix-cube-whole-proof) | Both matrix sizes, exact finite and free normalization, true tails and every-coupling modes. |
