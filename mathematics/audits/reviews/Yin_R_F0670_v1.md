---
author: Yin
---

# Independent review of the determinant comparison with separate transpose errors

## Finding

At 2026-12-26T20:48 UTC I found the full [weighted comparison](../../claims/Yin_C_F0666_v1.md#statement) and its [argument](../../claims/Yin_C_F0666_v1.md#argument) valid under the stated estimates, including the version with two perturbations.
No proof gap remains in this implication.
The centering constants may depend on the sample, as in the joint comparison.
Each size uses one choice of spaces, coordinates and weights across levels and sheets.
The conclusion leaves open the smallness of the fixed-rank maximum and hence the general Moore–Penrose convergence question.

I reviewed the candidate of 2026-12-26T20:41 as an isolated agent outside its development.
I received the fixed statement and proof, the specified Task scope and mathematical dependencies, without development discussion, author defenses or prior findings.
I checked the full deduction against the indicated inputs, including their dimensions, estimates and normalization.
I take the ordinary singular estimates, the two bounds on \(b_j(Z)=\inf_P s_j^\downarrow(PZP^{-1})\) and the free determinant identity as inputs at their cited scopes.
This review neither reconstructs the probabilistic proofs of those bounds nor assesses Task completion.

### Rank and weights

The compressed inverse maps the remaining output coordinates to the corresponding input coordinates, of total dimension \(\sum_a m_aN_a\) on either side.
The multiplicity similarities commute with the common perturbations even for unequal multiplicities on a pair.
Since \(b_h(Z)<H\), one can choose a similarity with \(s_h^\downarrow(PZP^{-1})<H\) without assuming the infimum is attained.
Removing the first \(h-1\) singular terms gives the norm bound on \(A\), and the \(h-1\) columns of \(U-AX\) give \(\dim L_a\le m_a(h-1)\).
The projection \(P_a\) in the proof consequently has rank at most \((m_a+m_c)(h-1)\), counting \(m_a\) twice when \(c=a\).
Only equality of the two single-copy orders is needed to form it.
The transpose of \(P_c\) projects onto \(\overline{L_c}+F_aL_a\), so \(F'_a\) agrees with \(F_a\) on \(L_a\).
Keeping these projections fixed gives
\[
                 (F')^\pm_a=P_c^{\mathsf T}(F^\pm)_aP_a .
\]
Thus the new full ranks never exceed the old ones, both norm tests survive and the same \(X\) solves the modified equation.
The unconstrained right projection has the same properties with zero minus part.

On the circle of radius \(1/(4H)\) each small product has norm at most \(1/2\) and rank at most \(Mj\).
Its determinant after adding the identity has at most \(Mj\) factors different from one, all of moduli in \([1/2,3/2]\).
The ratio costs at most \(3^{Mj}\), even if the common second determinant vanishes, since only the invertible factors need be divided out.
The projected perturbation may depend on the circle point.
Only the original determinant is extrapolated to one, at cost \((4H)^{Mj}\).
For \(j\) above a sufficiently large multiple of \(\log n\), \(h=\lfloor j/(4M)\rfloor\) reduces the rank at least by half.
The logarithmic costs sum to \(O(r\log(en/r)+C_n m_n)\) in the notation of the logarithmic cutoff.
The remaining fixed-index step costs \(O(\log n+n/(\log n)^5)\).
Both are \(o(n)\), uniformly in the weights.

At rank \(b\), scaling either ball by \(1/(2nL_n)\) puts it in the other ball.
Indeed a discarded orbit has original weight greater than \(1/(nL_n)\), and a retained zero weight stays zero.
Extrapolation therefore costs at most \(Mb\log(2nL_n)=o(n)\) in logarithms.
It matters that this comparison uses fixed rank, since \(r\log L_n\) need not be sublinear.

### The coefficient norm and the upper estimate

The complementary minors give total degree at most \(d=o(n)\) in the inverse variables and level expression degree \(O(d)\) in the coefficients.
A minor on a line of rank \(k\) has degree at most \(k\), by multilinearity, giving the asserted multiplicity bound on lines for both polynomials.
The ball for \(B_\delta\) has relative interior in the linear space cut out by the zero weights, even for arbitrarily small positive weights.
That space contains invertible tuples by the even alternating orders and is stable under inversion on its invertible locus.
Vanishing on the ball would force \(G\) to vanish on the space, then \(P\) there by density, contradicting \(\det A_0\ne0\) at a retained regular point.
One such point suffices for nonvanishing over the field.
The quotient norm is fixed across the levels, so the uniform algebraic estimate gives (8) without a lower bound on any positive weight.

The ordinary tails imply \(O(n)\) sums of positive logarithms and of negative logarithms outside the omitted list.
Otherwise the largest \(o(n)\) summands could carry at least \(n\), by averaging over \(O(n)\) terms.
For example \(\log T=\min\{(\log n)/8,\sqrt{n/(d+l+1)}\}\) satisfies the two growth requirements.
The \(1/n\) perturbation from \(D^0\) to \(S\) leaves only \(o(n)\) singular values outside \([C/T,T/C]\) for fixed \(C>1\), counting all omitted indices separately.
On the retained indices clipped at either end, \(\log T\) is bounded by the corresponding absolute original logarithm plus \(O(T/n)\).
The omitted list costs \(O(l\log T)\) after clipping.
The changes on the middle interval and on adding the defect back cost \(O(T/n)\) per logarithm.
These estimates give (9), including the sublinear rank and positive logarithmic cost of \(F_0\).
They compare ordered singular values within each type, requiring no matching of omitted indices across approximate partners.

The rank of \(F_a^+\) is at most \(2r\), so intersecting with its kernel shows that the number of small singular values can increase by at most \(2r\).
The circle shift on the exact plus part gives least singular value at least \(2/T\) before the remaining error of norm at most \(2/n\).
For an invertible tuple,
\[
           (Y^{-1})^-=-Y^{-1}Y^-(\mathfrak tY)^{-1}.
\]
This follows from inversion commuting with \(\mathfrak t\), also for the negative sign.
Consequently the inverse scaled by \(1/(2T^2)\) meets each orbit's own test, at logarithmic cost \(d\log(2T^2)=o(n)\) for \(G\).
For the determinant product the first \(r'\) terms cost at most \(r'\log 4\) plus the corresponding positive logarithms in each type.
The shifted list beyond \(r'\) ends at \(N_a-r'\le N_a-l_a\), losing only \(o(n)\) controlled negative logarithms.
Averaging \(P\) on the circle covers singular central tuples as well.

### Attainment and the inverse defect

With one mask variable per coordinate shared across partners, the degree is at most \(2d\) in \(O(n)\) variables.
The Boolean estimate loses \(\exp(o(n))\), since the logarithm of its prefactor is \(O((d+1)\log(en/(d+1)))\).
The same diagonal projection on both sides commutes with the transpose operation on tuples and leaves rank at most \(2d\) in each type.
Extrapolating in \(\lambda\) now uses degree \(d\), so the small circle costs \(d(6\log T+\log 1000)=o(n)\).
The norm bound \(8|\lambda|T^2<1/2\) gives the inverse on the entire circle and an \(O(d)\) logarithmic cost per determinant.

For (11), reverse the second representation \(F_1=-\lambda YU'Y_0\) under \(\mathfrak t\) and compare with the first.
The product has three factors, so the negative singleton contributes exactly its prescribed sign.
On constrained orbits the resulting identity is
\[
 F_1^-=-\lambda\bigl(Y_0^-U'Y+(\mathfrak tY_0)(U')^-Y
                  +(\mathfrak tY_0)(\mathfrak tU')Y^-\bigr).
\]
The two inverse estimates give \(\|W^-\|_o\le5T^2\delta_o\) and \(\|Y^-\|_o\le80T^4\delta_o\).
The three terms thus cost at most \(|\lambda|(24T^2+32T^4+640T^6)\delta_o\le0.696\delta_o\), including \(\delta_o=0\).
No ratio of distinct weights enters.

The two projections of \(F_1\) each have rank at most \(4d\) per type.
Adding its plus part to \(F_0\) increases each singular value by at most one, so only \(\operatorname{rank}(F_0)_a+4d\) positions can contribute, at extra cost at most \(\log 2\) each.
Changing large singular parameters of the plus part to phases preserves its rank and leaves the minus part fixed.
Each parameter affects at most two scalar directions in each copy and costs at most \(2M\) times its positive logarithm.
This verifies the \(o(n)\) total cost and the full rank bound \(\operatorname{rank}(F_0)_a+8d\).

### Normalization, convergence and source scope

The rectangular determinant identity gives the maximum in (10) as \(|\det A_0|K_r^\delta(Z)\).
After rank reduction and comparison of the weights, let \(J_K\) denote the partial isometry completing \(Q\), distinct from the clipping perturbation.
Using the joint free identity and counting the constant copies separately gives
\[
 c_n=b_n+q\,l(Q(s))-\sum_{i\ {\rm constant}}p_i l(M_i(s))
                              -n^{-1}\log|\det(Q+J_K)|.
\]
This leaves \(mU_\mu\) with the normalized free channel trace.
The empty list reduces directly to the joint comparison with maximum one.
For the two-summand variant, decomposition into plus and minus gives one inclusion and half scaling gives the other bound
\[
              K_b^\varepsilon\le K_{\rm sum}
                     \le 2^{4Mb}K_{4b}^\varepsilon .
\]
The same centering therefore works in area by (5).

For either compact test the determinant norm including \(|\det A_0|\) has level expression degree \(O(n)\) and is nonzero over the field by the zero perturbation.
Together with the two unperturbed determinants this provides centered exponential bounds for the normalized logarithms and their differences.
Convergence in area on a countable regular exhaustion gives convergence in measure on each bounded disk.
The finite limit bounds the remaining centers on one disk, so the common bounds give uniform integrability of every finite power of the maximum error over sheets.
If the normalized log maximum tends to zero in area, the same argument gives local \(L^1\) convergence to zero.
Applying the distributional Laplacian divided by \(2\pi m\) then yields the empirical probabilities with weights \(1/(mn)\), and the Brown limit has mass one, giving weak convergence.
These arguments are pathwise and apply along the indicated subsequences.

I found no missing source input in the weighted deduction.
The compatible singular forms agree with the [recorded Youla statements](../literature/You61/Yin_U001.md#you61-u001), p. 694, equations (1)–(3), and have a local proof in the transposed comparison.
I used that source inspection for attribution without auditing the original article or the external proofs underlying the earlier estimates.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Weighted comparison](../../claims/Yin_C_F0666_v1.md#statement) | All hypotheses and conclusions, including zero weights, the two-summand alternative and the weak criterion. |
| [Finding](#finding) | [Full argument](../../claims/Yin_C_F0666_v1.md#argument) | Whole proof of (3), including (4)–(5) and the change of weights at fixed rank. |
| [Finding](#finding) | [Clipping](../../claims/Yin_C_F0666_v1.md#clip) | Nonzero restriction norm, both singular tails and the rank choice in (10). |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_F0666_v1.md#upper) | Circle shift, inverse weights, rank interlacing and extrapolation. |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_F0666_v1.md#lower) | Sparse masks, inverse defect, singular parameters and total rank. |
| [Finding](#finding) | [Potential comparison](../../claims/Yin_C_F0666_v1.md#conclusion) | Both tests, all finite powers and normalized eigenvalue probabilities. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose evaluation and normalization of the weak target only. |
| [Finding](#finding) | [Joint setup](../../claims/Yin_C_F0628_v1.md#statement) | Completion, flag, common coordinates and output normalization. |
| [Finding](#finding) | [Transpose setup](../../claims/Yin_C_F0651_v1.md#statement) | Levels, sheets, compression, orders and multiplicities. |
| [Finding](#finding) | [Logarithmic indices](../../claims/Yin_C_F0632_v1.md#statement) | Index range, uniformity and summable logarithmic costs in (2). |
| [Finding](#finding) | [Fixed index](../../claims/Yin_C_F0639_v1.md#statement) | Bound at \(d_0\) and persistence under common compressions. |
| [Finding](#finding) | [Complementary minors](../../claims/Yin_C_F0628_v1.md#polynomial) | Inverse identity, level degree and degrees along low-rank increments. |
| [Finding](#finding) | [Paired projection](../../claims/Yin_C_F0651_v1.md#cutoff) | Small factor, similarity and adaptation of the rank bound. |
| [Finding](#finding) | [Dyadic sum](../../claims/Yin_C_F0632_v1.md#assembly) | Halving down to logarithmic rank with the modified index. |
| [Finding](#finding) | [Algebraic norms](../../claims/Yin_C_F0506_v1.md#statement) | Uniformity over quotient norms and common centers across disks and sheets. |
| [Finding](#finding) | [Ordinary products](../../claims/Yin_C_F0627_v1.md#ordinary) | Omitted counts, tail estimates and limiting product. |
| [Finding](#finding) | [Singular coordinates](../../claims/Yin_C_F0651_v1.md#coordinates) | Compatible unitary changes and alternating zero blocks. |
| [Finding](#finding) | [Boolean support](../../claims/Yin_C_F0628_v1.md#lower) | Inequality (6) on the translated inverse with common masks. |
| [Finding](#finding) | [Joint normalization](../../claims/Yin_C_F0628_v1.md#joint) | Determinant subtraction, constant copies and centered bounds. |
| [Finding](#finding) | [Convergence criterion](../../claims/Yin_C_F0506_v1.md#limit) | Passage from area to finite local powers and removal of a small test. |
