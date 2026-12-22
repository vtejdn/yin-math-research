---
author: Yin
---

# Fourier stability and the uniform estimate for generalized inverses

## Finding

At 2026-12-22T20:37 UTC I completed an independent review for Yin of the full [statement](../../claims/Yin_C_A1309_v2.md#statement) and [argument](../../claims/Yin_C_A1309_v2.md#argument) of C1309 v2 as registered [at 2026-12-22T20:33 UTC](../../claims/Yin_C_A1309_v2.md#decision-initial).
I worked in a separate context and took no part in developing or revising the proof.
I read v2 first, then C1308, the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope, and the supporting sources and review of C1308 at the uses below.
I received no proposer discussion, defense or earlier review of C1309 and consulted no earlier version of it.

The argument proves (1)–(3), the sequential and exact scalar assertions, and all the stated uniform equivalences.
The conclusion for a fixed template tests boundedness of the negative logarithmic integral by the existence of suitable residuals.
It supplies no such residuals with a new bound and leaves the lower-bound questions of A0006 undecided.

### Inputs and source checks

I checked [C1308 (2) and the transfers](../../claims/Yin_C_A1308_v1.md#statement) against its [argument](../../claims/Yin_C_A1308_v1.md#argument) and used [R1259](Yin_R_A1259_v1.md#finding) for its independent coverage of these inputs.
In [the array](../../claims/Yin_C_A1308_v1.md#the-array-and-the-projection), the first factors span a range of trace at most \(r_i\) by polar decomposition.
The complementary factors act by multiplication on the right of that rectangular matrix, so the commuting complementary projections kill the slices even for unbounded factors.
The [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) uses the [right coset decomposition](../../claims/Yin_C_A0169_v1.md#finite-index-and-free-factors), preserving spectral cuts and traces without a countability restriction.

In the [one-position estimate](../../claims/Yin_C_A1308_v1.md#one-position), the two restrictions of \(U_p\) give the quarter bounds by the cut inverse as in [C581 (10)](../../claims/Yin_C_A0581_v1.md#two-bounds-on-one-singular-subspace).
Together with C1308 (8)–(9) these yield \(F_x(8(M+\sqrt M)t)\le 8\tau(P_pK)\) and the quadratic bound.
For matrices, the \(n^2r\) first factors still give commuting projections.
The two matrices of entrywise traces in the overlap calculation are positive, so bounding one by its ordinary trace times the identity costs at most a factor \(n\) with normalized trace.
Restoring the sum trace gives constants uniform in the groups for fixed \(n,h,r\).

I checked the [AP18 source record](../literature/AP18/readme.md#central-spectral-variables) against the undated draft, [§2.2, pp. 31–34](../../literature/pdf/AP18.pdf#page=37) and [§7.2, pp. 102–105](../../literature/pdf/AP18.pdf#page=108).
I accept Propositions 2.2.1, 2.2.4, 7.2.1 and 7.2.3, Lemma 7.2.7 and Theorem 7.2.8 at statement and applicability level without a new proof audit.
Finite matrix amplifications admit faithful normal tracial states, and a common trace rescaling in rectangular corners preserves support comparisons.
These results justify the spectral cuts, support identities, join bounds and closed algebra operations.
I verified the finite diagonal attribution in [Tao16, Lemma 1](https://terrytao.wordpress.com/2016/05/18/a-symmetric-formulation-of-the-croot-lev-pach-ellenberg-gijswijt-capset-bound/).
The proof uses its own estimate in (4)–(10).
I found no unresolved source use.

### Weighted projection estimate

For \(g\ne l\), the \(m\) terms in \(u_g^*u_l\) before division by \(m\) are distinct group elements, giving (4).
For \(a=|A|\), one has \(\operatorname{Tr}(S^2)=a+a(a-1)/m\), \(SJ=S\), and \(\operatorname{Tr}(J)\le a\) by the join bound.
Thus Cauchy–Schwarz against \(D\) costs at most \(a\sqrt{d/m}\) in (5).
The positive weights have countable support, and their strict superlevel sets have finite size for every positive level.
Integrating the cardinality gives \(\sum_g w_g\), while the constant term contributes at most \(d\sup_g w_g\).
This verifies (6) also for empty support.

The normalized column in (7) is an isometric image of the Fourier vector.
For each \(D_i\), a different tensor factor still distinguishes different labels because \(h\ge2\).
Consequently (6) applies to the squared norm off \(A\) with weights \(|c_g|^2\), whose maximum is at most \(\|z\|_2^2/L\).
This proves (8) with squared error \(O_{h,r}(m^{-1/3})\|z\|_2^2\).

Both maps in (9) are orthogonal projections applied to isometric families.
For \(V\), each diagonal defect is bounded by the sum of the individual defects, so (5) gives (9).
In the matrix of the tensor, \(V^{\mathsf T}\overline V=(V^*V)^{\mathsf T}\).
Writing \(H=(I-V^*V)^{\mathsf T}\), the identity \(W^*W|UT|=|UT|\) gives
\[
  \operatorname{tr}(T^*U^*WHW^*UT)=\operatorname{tr}(|UT|^2H).
\]
Since \(0\le WHW^*\le I\) and \(UU^*\le I\), the combined defect is a positive contraction of trace at most \(r+\delta\), where \(\delta=L\sum_i\sqrt{r_i/m}\).
Its diagonal can spend at most one unit per coefficient.
Filling the largest squares first gives at most the sum of the first \(r\) squares plus \(\delta\|z\|_2^2\), including \(r=0\) or fewer than \(r\) coefficients.
Both \(\delta\) and the relative norm error from (8) are \(O_{h,r}(m^{-1/6})\).
The difference of squared projected norms costs at most twice \(\|z\|_2\) times the projected remainder norm.
Orthogonality of Fourier coefficients now gives (10).

On the common right cut \(e\), each truncated entry agrees with \(X_p e\) after restriction.
The factor \(1/\sqrt M\) cancels the column norm cost \(\sqrt M\) for the residual.
The right pieces at \(e\) and \(1-e\) are orthogonal in trace square norm, with squared norms at most \(t^2\) and \(R^2\tau(1-e)\).
The join bound for the discarded cuts gives (1).

### Limits and the matrix equation

Repeated squaring gives a bound \(C^{-1}\rho^{2^k}\) on each interval \([C^kt_0,C^{k+1}t_0)\), with \(\rho=Ca(t_0)<1\).
Thus \(R^2a(R)\to0\) and \(D=\int_0^\infty 2s a(s)\,ds<\infty\).
At each fixed \(R\), the cut second moments are bounded above by the integrals of \(2s F_{x_j}(s)\) up to \(R\).
The integrable majorant \(2s\) there allows an upper limit bounded by \(D\).
Taking the upper limits first in \(j\) and then in \(R\) in (1) leaves at most \(t^2+C_{h,r}m^{-1/6}D\).
Hence successive fixed cuts can meet both the moment bound and errors tending to zero beyond successively larger indices.
Tightness removes the discarded spectral part in measure, and the moment bound controls every retained coefficient.
For one exact test the same estimate gives square integrability, so the cuts converge in trace square norm and zero distance forces support of size at most \(r\).
Each diagonal group element separates at one coordinate.

Failure of (2) forces \(u_j>\theta/C_0\) by subtracting the residual term in the quadratic bound for \(K_j>C_0\).
The sum of the three error tails is at most \(n/K_j\).
The strict lower bound at \(K_jt_j\), right continuity and decay at infinity give a positive finite \(s_j\) with both claimed quantile inequalities, even at atoms.
Since \(t_j/s_j\to0\), all three scaled errors vanish in measure.
The residual remains admissible by scaling one factor per slice.
Repeated squaring from level one gives tightness after adjoining the finitely many initial tests at each tolerance.

Left contraction decreases singular tails and the same holds on the right by taking adjoints.
This gives entrywise tightness and convergence, and the converse convergence follows by common right cuts for the finitely many single-entry matrices.
Uniform bounds on the coefficients and numbers of terms bound \(p_j\), \(B_j\) and both products in (11) in operator norm.
For such products convergence in measure implies (11) by splitting the trace at any positive threshold and then decreasing it to zero.

With the sum trace, matrix units times group elements are orthonormal.
The input labels number at most \(n^2r\), and the output labels come from multiplying them by a bounded number of terms.
Each matrix entry of the restricted multiplication map is a sum of bounded length from a finite list.
After ordering the labels only finitely many matrices occur, giving a uniform bound on the inverses on the positive singular subspaces.
For a zero map the whole domain is its kernel.
Thus (11) controls the distance to the exact kernel and \(\pi_j q_j=q_j\) gives
\[
  \|q_j\|_2\le\|\pi_j p_j\|_2+\|q_j-p_j\|_2\to0 .
\]
This contradicts the strict lower tail of \(y_j\) at \(1/2\) without any assumption on ranks.

### Consequences for generalized inverses

For \(B=U|B|\), \(B^\dagger=|B|^\dagger U^*\) gives \(BB^\dagger=UU^*\) and \(\pi B^\dagger=0\).
Polar transport gives \(F_{B^\dagger}(e^u)=\operatorname{Tr}_G\mathbf1_{(0,e^{-u})}(|B|)\), also for \(B=0\).
The shift in (2) loses at most \(n\log K\) for any \(R\ge0\), yielding \(J_R(B^\dagger)\le 2n\log K+2KJ_R(Y)\).
A uniform residual bound may therefore use different slices for each \(R\), since monotone convergence is needed only on the inverse side.
The bounded positive logarithmic part of \(B\) gives the claimed determinant equivalence.

For whole operators each proposed bound or uniform integrability assumption gives tight residuals.
The limiting supremal inverse tail is then at most half itself by (2).
This verifies the tightness hypothesis of [C1308's moment transfers](../../claims/Yin_C_A1308_v1.md#integration-and-fixed-matrices).
For each positive exponent the geometric and polynomial grid weights there have bounded adjacent ratios, so the contracting convolution preserves both bounded sums and uniformly vanishing sum tails.
Taking zero slices preserves the spectral distribution and gives all reverse implications.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1309_v2.md#statement) | Equations (1)–(3), sequential approximation, exact support, the matrix quantifiers and all uniform equivalences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1309_v2.md#argument) | Whole proof including (4)–(11), all dependency uses, spectral cuts, quantiles, finite support maps, integration and transfer of moments. |
