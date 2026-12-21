---
author: Yin
---

# Independent review of rank profiles and quadratic annihilators

## Finding

At 2026-12-21T15:59 UTC I found the full [statement of C1109](../../claims/Yin_C_A1109_v1.md#statement) proved by the [argument](../../claims/Yin_C_A1109_v1.md#argument) in the working file with Git blob hash `92154066a9edb9742cdd90c890b9f54b37033010`.
I reviewed the proof for Yin in a separate agent context and took no part in its development or repair.
I received the fixed input, scope and human objective without development dialogue or author defenses.
I formed my initial findings from the mathematics and necessary inputs before consulting assessment outcomes or prior project reviews.

The proof gives the right and left dimension bounds one and three in dimensions five and six, respectively, and the degree estimates for all \(r\ge3\).
In dimension five a single quadratic annihilator would force (2).
Its existence and the general domain question remain open here.
This finding gives no Task completion verdict.

### Corners, exchange and localization

Elimination over \(D\) reduces a rectangular matrix to a partial identity by transformations invertible also on affiliated columns.
For independent columns the Gram matrix therefore has trivial kernel and its inverse lies over \(D\).
This verifies the projection formula and the integrality used for spaces defined over \(D\).
On the two corners in (3) the identity traces are \(H,rH\).
Division by \(H\) gives the normalization of C1106 and leaves the adjoint unchanged, since positivity and pairing with \(1-A\) imply that \(T(X)\) is supported on \(A\).
Rescaling the increasing quantile to mass \(H\) gives (3) and (4).
The best linear lower bound through the origin gives the lower endpoint, while the complement identity identifies the best upper intersection bound with the upper endpoint.
The common endpoints cancel affine terms in (5), and the hinge tests have the stated direction by convex duality.

For (7) I checked the exchange sum on the symmetric block using the \(m+1\) coset representatives, including the identity.
The identity Fourier coefficient gives the trace \(d_m m w/r\).
In the second moment, moving the simultaneous group action through the exchange leaves the pair \(B,B^*\) of the proof.
The two contractions of the matrix units give \(\operatorname{Tr}(BB^*)\) and \(|\operatorname{Tr}B|^2\).
The coefficients of \(x^m\) in the two generating functions are \(\binom{m+r-1}{r+1}\) and \(\binom{m+r}{r+1}\), giving the factors in (7), including zero for the first at \(m=1\).
The trace \(L^2\) pairing sums the contractions to \(w,L\) over all outer indices and group elements.

For \(w>0\), writing \(s=L/w\), the second trace moment of \(1+D_m\) divided by \(d_m w\) is
\[
                  \frac{(r+m)(r+m+1+ms)}{r(r+1)}.
\]
For \(1-D_1\) the second moment is \((r-2+s)w\).
Removing the kernel in each Cauchy–Schwarz estimate gives (8).
An invertible change on the old rows preserves both exchange conditions and ranks after twisting.
Thus one may take the infimum in (4) by continuity and monotonicity.
I read “minimum” in the localization paragraph as this infimum.
The argument neither establishes nor needs attainment by an invertible multiplier.

For successive cuts \(p\le p'\), the kernel left after projecting the old rows onto \(p\) comes from \(X\wedge\Phi(A-p)\).
Projection of this kernel onto the next rows has range \(X_i\), and further projection onto \(e\le p'-p\) has rank \(u_X(p+e)-u_X(p)\).
Optimality at the two endpoints bounds this increment below by \(\alpha\mathrm t(e)\) and bounds \(w_i-u_{X_i}(e)\) above by \(\beta\mathrm t(A_i-e)\).
The first interval can start at zero even with an atom there.
Twisting preserves these kernels and ranges, and the old row maps commute with the exchanges.
Consequently the successive rank increments for the constrained spaces are bounded by their counterparts on the \(X_i\), also for a partial sum ending at any chosen spectral cut.
For \(w_i>0\), (7) at \(m=1\) gives \(L/w_i\ge1/r\) on every changed space, forcing \(\beta\ge1/r\).
Zero images contribute nothing.
Uniform continuity on the compact slope interval and \(w_i=\mathrm t(A_i Z_X)\) justify the integral bounds (6) and their partial versions without splitting atoms.

### Successive symmetric spaces

On a fully symmetric tensor orthogonality to the symmetrized image can be tested before symmetrizing.
This gives the formula for \(B_n\), and symmetry in the last pair together with symmetry in the first \(n\) letters gives \(B_{n+1}=Y(B_n)\).
For \(U\le B_n\), the upper intersection test for \(B_n\) also holds for \(U\).
Equation (8) therefore bounds the trace of \(Y(U)=B_{n+1}\wedge\Phi(U)\) by \(f(t_n)\mathrm t(U)\).
The initial value \(r-c_F\) follows by complementing \(E\) inside the projected rows, giving (1) and (9).

The zero cut is the kernel of \(T(B_{n+1})\) inside \(B_n\) by trace faithfulness.
The conjugate twist formula preserves entries over \(D\), so a proper support here costs at least one unit of trace.
This argument requires no integrality of general spectral cuts.
For (10) a cut at any price above the lower end has positive image dimension \(w\) by full support.
The initial projection of the row map has this same trace, and appending a letter twists that projection.
Thus the image of \(Y(X)\) has rank at least \(sw\) and at most \(f(t)w\).
Inverting \(f\) and taking the limit gives (10), including the start at \(s=0\).

### Bounds in dimensions five and six

Linear injectivity gives \(a_1=0\) and forces \(r(1-w)\le d_2(1-h)\) on the complementary input.
Applying the same test to the reversed form and using the complementary initial projection gives \(c_F\ge2/(r+1)\).
Without a positive partner the exterior map is injective.
With a partner \(H_0\) its balanced product projects to rank \(u_{H_0}(\operatorname{rp}(\Phi(p)F))\), at least \(2w/(r+1)\) by the same linear test.
The bottom cuts then give the second line of (11).
Reversal also exchanges right and left quadratic annihilators and preserves their respective dimensions.

I recomputed the rational bounds from the functions and interval lengths.
Proper support for \(B_2\) would give at most \(9,14\) in the two dimensions.
For \(B_3\) the corresponding bounds are \(351/17,3724/101\), below \(21,39\), respectively.
This gives (12) throughout the required cases, including \(a_2=1\) in dimension five.
For a positive partner in dimension six the secant gives \(350/9<39\).

In (13) the rank gained by adding the rows \(p\) is exactly the loss of dimension of the orthogonal complement \(B_{m+1}\) on imposing the additional vanishing condition.
This is \(w_m\), so subtracting the new image rank from \(d_m(1+h)\) gives the displayed kernel dimension.
In (14) replacing length \(b\) increases the integral of the slopes by \((r-v)b\).
Convexity makes the successive secant slopes decrease as the replaced values decrease.
For the first line of (11), the two initial integrals are \(9/11,95/87\).
The maxima in (15) have the stated breakpoints and endpoint values \(10,15\).
Summing \(J\) of each slope times its length gives \(103729/4730<22\) and \(711475/18618<39\).

### The positive partner and the remaining cut

For \(r=5\) the second moment bound \(15/7\) excludes a positive space of dimension at least two, which would force \(7/3\).
For the remaining line the projected kernel has rank at least \(u_E(e)/3\).
Inserting it in the exterior cut gives the middle line of (16), with the other two supplied by (11) and the symmetric cut.

I checked (18) using \(D_1R=R\) and the trace \(5w\) of the identity on the compression.
On the negative space the squared magnitude of \(D'\) is \(64/49\).
On \(K_2(X)\) the two exchanges have equal compressions by conjugation with the last swap, and their sum compresses to \(-1\).
The lifted \(R\) is positive, so the compression of the lifted \(D'\) is at most \(-9/14\).
Its squared tracial \(L^2\) norm is bounded by the trace of the lifted square on \(S\), since multiplication by a projection is contractive in this norm and \(K_2(X)\le S\).
Tracing the last letter gives the factor three and hence \(3(14/9)^2=196/27\).

For the cut \(e\) at \(11/20\) the positive dimensions in the first intervals sum to at least \(u_E(e)/3\ge\mathrm t(e)/7\).
This single bound on the sum suffices for the subtracted term in (18).
At \(11/20\) the margins between the first interpolant slopes and \(C_m(v+3/7-9/49)\) are \(921/1280,928/5805\), both positive.
The interpolants also exceed \(G_m\) there, and convexity gives domination on the remaining intervals.
The starting integrals in (17) with the slopes of (16) are \(1993/2240,1158/301\).
The selected affine upper bounds in (14) have intercepts \(5/4,1214/301\) and slopes \(35/16,449/43\), giving (19).

Under \(a_2\ge2\), integrality and (9) force \(b_3=22\).
For a two-dimensional kernel \(Z\), symmetry identifies \(Y(S_2\ominus Z)\) with the orthogonal complement of \(ZS_1\) in \(S_3\).
If the multiples had dimension at most five, both supports in that argument would be full and the secant would give at most \(149/5<30\).
Thus \(a_3\ge6\), and \(21\cdot119/61<41\) forces full support for \(B_4\).
Three uses of (10) give a lower endpoint of at least \(3/7\) for \(B_2\).
At the cut of price two, twisting twice restricts to the symmetric block used for \(w_2\).
The two secants yield \(w\le2h-70/89\) and \(h\ge490/979\).
Substitution gives \(a_2\le537296/294679<2\), a contradiction.

For \(a_2=1\) the upper endpoint estimates \(63/22,45/16\) precede the use of the two-dimensional kernel.
At mean \(5/2\) the secant on \([221/97,63/22]\) gives \(21/4\).
Any increase of the lower endpoint consistent with that mean would strictly decrease this bound by strict convexity, contradicting \(b_3=21\).
Together with (12) and the characterization of the lower end in the original corner this proves (2).

### Input coverage

I checked the cited arguments against [R1060](Yin_R_A1060_v1.md#finding), [R1062](Yin_R_A1062_v1.md#finding) and [R1063](Yin_R_A1063_v1.md#finding).
Removing the later assessment additions and restoring the initial selectors in memory reproduced all three reviewed hashes.
I used that unchanged coverage for the unitary twists, nonvanishing and optimal law, checking the actual interfaces above, including the dimension-five input from [C1104](../../claims/Yin_C_A1104_v1.md#both-extremal-eigenspaces).
I reused the Anantharaman–Popa draft evidence for [tracial quotients](../literature/AP18/readme.md#tracial-ultraproducts) and [spectral and affiliated operations](../literature/AP18/readme.md#central-spectral-variables) at the scopes checked in R1060 and R1063, without a new audit of the external proofs.
I checked [C430](../../claims/Yin_C_A0430_v1.md#statement) and [its review](Yin_R_A0372_v1.md#graded-rank-tests) only for the distinction between ordinary graded examples and the unanswered question in the twisted models.
No sofic approximation enters the proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1109_v1.md#statement) | All quantifiers, both sides of multiplication, degree bounds, exchange tests and necessary cut. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1109_v1.md#argument) | Whole proof, including all partial estimates, endpoint cases and both dimensions. |
| [Finding](#finding) | [Cuts and exchanges](../../claims/Yin_C_A1109_v1.md#cuts-of-a-space-of-columns) | Equations (3)–(8), matrix corners, exchange moments, localization and partial sums. |
| [Finding](#finding) | [Symmetric spaces](../../claims/Yin_C_A1109_v1.md#successive-symmetric-spaces) | Equations (9)–(15), iteration, integrality of support traces, lower endpoints, partners and enlargement. |
| [Finding](#finding) | [Positive partner](../../claims/Yin_C_A1109_v1.md#the-positive-partner-in-dimension-five) | Equations (16)–(19), both compressions, kernel growth, final contradictions and the residual bound (2). |
| [Finding](#finding) | [C1102](../../claims/Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Extension to affiliated and division-ring entries, tensor transport, reversal, complementary supports and trace adjoint. |
| [Finding](#finding) | [C1105](../../claims/Yin_C_A1105_v1.md#decision-reviewed-transferred-cut) | Linear injectivity in dimensions five and six and ranks of projected partner columns. |
| [Finding](#finding) | [C1106](../../claims/Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | Extreme cuts, convex trace infimum, quantile formula and invariance of the lower ratio under the stated extensions. |
| [Finding](#finding) | [C430](../../claims/Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) | Context for the remaining domain and generic rank problem only. |
