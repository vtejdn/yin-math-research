---
author: Yin
---

# Independent review of the logarithmic cutoff for common perturbations

## Finding

At 2026-12-26T16:32 UTC I completed an initial independent mathematical check of the [statement](../../claims/Yin_C_F0632_v1.md#statement) and [entire argument](../../claims/Yin_C_F0632_v1.md#argument) in the December 26 version of Yin_C_F0632_v1.
I was the isolated reviewing agent, with no role in developing the proof.
I read the fixed candidate and its indicated mathematical inputs, without development discussions, defenses or prior review findings.
The bindings below distinguish the argument under review from the results and methods used at its interfaces.

**Verdict.** I find the proof sufficient for (1), (2), (24) and (25), including the claimed modes of convergence and the weak convergence criterion.
I found no mathematical gap requiring repair in this version.
The assumptions include injectivity of \(Q(s)\), the chosen simultaneous channel bases and the level-independent choices of spaces and widths in the common comparison.
The estimates allow singular finite denominators, arbitrary cross-size coupling and subsequent common compressions selected from the array.
The oscillation of the remaining logarithmic test on the original arrays is still open.
This finding gives no completion verdict for Axis B.

### Rank reduction and the pair of frames

In (3) the same similarity acts on both sides of the common perturbation, so it leaves the determinant unchanged.
At radius \(1/(2H)\), the identity \(X=D(U-AX)\) persists after restricting the right support of each \(F_a\) to the components of \(U-AX\) in all copies.
This uses at most \(m_a(d-1)\) dimensions in type \(a\).
Both equations determine \(X\) uniquely there, so the two determinants have precisely the same second factor, even if it is zero.
The first factors have ratio in modulus at most \(3^{Mr}\) by the bound on the number and moduli of the nonzero eigenvalues of \(DA\).
Reversing the polynomial of degree at most \(Mr\) costs at most \((2H)^{Mr}\).
Thus each application can use its own similarity and requires no bound on the first \(d-1\) singular values.

The orbit closure is invariant under each allowed conjugation, and coercivity gives a minimizer on it.
For \(L=B'(B')^*/h^2\) the variation of \(L\) is \(JL+LJ-2B'J(B')^*/h^2\).
The trace derivative is valid at a multiple eigenvalue, including the cutoff at one, because the scalar function is continuously differentiable there and interpolation matches its first derivative.
Cyclicity and the singular decomposition give the two \(f\)-terms with opposite signs.
Independent Hermitian variations in the types therefore equate the two partial traces in each type.
At least \(d\) singular values at the minimizer exceed \(2h\) by continuity and the strict infimum hypothesis.

For the resulting eigenvalue \(\lambda\ge 3d/(4M)\), the approximation by an actual similarity costs at most \(\lambda/100\) in either partial trace.
The basis chosen by the determinant bound in (5) controls every row in the truncated unit set by replacement of one basis row.
One limiting projection works for all rows, since each fixed row of cost at most one lies in every sufficiently large truncation.
Scaling arbitrary multiples of a row of cost zero also gives (5) there.
For either weighted frame the positive loss in partial trace has norm bounded by its trace, at most \(m_a\lfloor\delta d\rfloor\le\lambda/75\).
Thus the two vectors in (4) are within \(1/20\) of the same unit vector, and their pairing has modulus greater than \(1/2\).
Cauchy–Schwarz for the positive partial trace gives the required lower bound for the minimum over restrictions, including rows of arbitrarily large norm and separate restrictions of the two frames.

### Projection equations and visibility

The two kernels of \(Q_\sharp\) and its adjoint have the same image under \(\mathcal E\).
The independent block coordinates indexed by \(i,j\) give the sums of both physical kernel images in every active channel.
Since the masked data vanish on \(T\), the orthogonal complement of the source constraint for \(T_0\) is precisely \(T_0^*\mathcal E\ker Q_\sharp\), and the corresponding assertion holds for \(S_0\) with the adjoint kernel.
This justifies both the solvability tests and the homogeneous corrections in (7)–(8).

After undoing the output change on the right, the first forcing is perpendicular to \(\ker Q\), so the first equation still requires \(P_0c\perp\ker Q\) in the notation of the middle solution calculation.
The last variable belongs to \(\ker Q^*\).
The changed middle input equals \(V_M^{-1}c\) up to a channel image of that last variable, killed by the projection.
The middle forcing \(U_M^{-1}\kappa S a\) is perpendicular to \(J_0\ker Q^*\), so the filling term vanishes.
The adjoint equation has zero first forcing, last forcing perpendicular to \(\ker Q^*\), and middle forcing \(V_M^{-*}\iota T_1 b'\).
Extraction uses \(U_M^{-*}\) and yields \(Z^*T_1 b'\).
Thus the two systems use adjoint completions even for nonunitary changes.

The repeated source projections commute with the similarities and their adjoints.
The positive right and left singular spaces of \(PBP^{-1}\) lie in the two allowed source ranges.
Using \(P^{-1}V\Sigma^{-1}\) and \(P^*U\Sigma^{-1}\) therefore gives (10), with the weighted frames since \(D_w\) commutes with \(\Sigma\).
The selected noise submatrix equals \(c_* I_{m_{a_0}}\), giving \(c_*w_0^*P_{a_0}P_{a_0}^{-1}v_0\) in (11).

The Hermitian substitution works for both added denominator orientations.
In the enlarged algebra the lift with zero diagonal on constant simple types becomes zero on the additional summands after taking a high power.
Sandwiching with the chosen type selector leaves an invertible triangular corner on that type in the original system.
A polynomial with zero constant term restores its identity and preserves the zeros on the added summands.
This yields the pure common units in every power of the noise ideal.
At each removal of a common noise kernel the new input rows are its annihilator, spanned by the preceding output rows multiplied by noise coefficients.
The invertible substitution identifies the two amplified row spaces, so sufficiently many noise letters put the trace row in the final quotient, giving (13) with fixed bounded maps.
The transposed system acts on the conjugated left columns and uses the transposed output units.

Annihilating (13) at \(l_0\) sites after the initial restriction costs at most \(p l_0\) more dimensions, within the allowance of (4).
Applying the common \(T_{1,a_0}^*\) gives the row \(\rho_{\cdot l_*}P_{a_0}^{-1}\) on \(U_{a_0}\) because it kills \(\mathcal E w\).
On the left, conjugating the calculation for \(S\) gives \(\rho_{\cdot i_*}\overline{P_{a_0}^*}\) on \(\overline V_{a_0}\).
This proves the two lower bounds for \(f(l_0)\) without a loss depending on the conditioning of \(P\).

The exterior estimate applies to the final quotient because its noise maps are jointly injective and its residual is in the omitted ranges plus the distinct Gaussian column spaces.
The lower stretch perpendicular to the filtered old columns prevents the new columns from reducing the old minimum by more than a fixed factor.
Counting each physical Gaussian column once gives \(2s\sum_a p_a\) columns.
The recurrence then bounds \(f(l-1)-f(l)\) by \(C(1+c_l^{-1})f(l)/l\), giving the two logarithms upon iteration.
For the opposite bound the finite noise row span determines the final quotient, so the two-type vector estimate applies before the inverse bound in the omitted-column argument.
The extra colors contribute free omitted columns and have zero noise maps on the retained square, preserving the dimension inequality.
On failure of (12) with \(\rho v\ne0\), the Gaussian combination has small expected squared observation on the selected sites.
Each large quotient site is detected with probability at least \(9/32\), by the second moment bound for its squared norm.
The count and Markov's inequality hence force the asserted upper bound for \(f(\lfloor\xi_*n\rfloor)\), contradicting the lower bound for large \(C\) in (9).
For \(\rho v=0\) the non-strict threshold in (12) already gives the count.

### Joint deletion and arbitrary parameters

Given the other positions of the random subset, the left vanishing conditions cost at most \(D(l-1)\) dimensions.
The test with \((\mathcal H_{j_*}v)^{\mathsf T}\) has strictly positive threshold by (11), so none of the other positions uses up a detected site.
After omitting the \(o(n)\) bad rows the expected number of successful positions is at least \(\beta l/2\), giving probability at least \(\eta\) of \(\eta l\) successes.
This argument works for each full witness, without a union over all subsets.

The diagonals and edges meeting the reserved interval determine \(T\).
The remaining edges of the rectangle are independent between deleted rows given the revealed data, since each undirected edge occurs only once.
Equation (17) follows by subtracting the restricted right equation from the left equation tested on a zero extension.
The correction in (16) restores the missing summand at \(i\), and every other deleted left value is zero.
In (17) the factors paired with \(P T_{0,I}^*X(\mathbf z)\) and \(P a'\) are \(P^{-*}b''\) and \(P^{-*}S_0^*Y(\mathbf y')\), with norms at most \(e^{-t_d}\) and one.
This gives (18) after dividing by the nonzero pairing.

For the coefficient condition, vanishing on \(\Lambda\) followed by annihilation of the prescribed dual subspace costs at most \(Dl+D\le\delta d/2\).
The unit combinations have norm at most \(\sqrt3\) in (15) and solve the principal equations.
Testing their values on the sites in (12) proves the distance bound for every normalized row and subspace.
The condition itself is defined entirely by revealed data and parameters.
The conditional row estimate applies at ratio \(O(e^{-t_d/2})\) without conditioning on visibility or kernel projections.

For a complex-linear functional with coefficient column \(g\), its squared dual norm is \(g^*(G^{-1})^{\mathsf T}g\).
The strictly negative directions of the subtracted form have nonzero \(\lambda(\rho)\), hence can be normalized to one.
The positive Gram determinant clears denominators and the principal minors give a fixed number of degree \(O(n)\) tests per row.
The two translates at representatives of the finitely many patterns also cover equality, including zero polynomials.
The revealed condition restricts the allowed parameters without increasing the count.
For each witnessing parameter the conditional expected copy count is at most \(\eta l/8\).
Markov's inequality and independent swaps on the row pairs thus give (19), since the count difference for a fixed pattern has tail at most \(\exp(-\eta^2l/8)\).
The paired laws may vary with the row.
The finite tests and sections are measurable by real quantifier elimination, and the frame events increase as \(\varepsilon\) decreases.
Since \(l=\lfloor\delta d/(8D)\rfloor\), summing (19) over \(d\ge C_0\log n\) costs \(O(n^{-12})\) for \(C_0\) large in terms of fixed dimensions alone.

### Transfer, widths and area

The denominator nullity is \(o(n)\) almost surely.
One can start stage \(j\) at \(n_j\) so late that \(\sup_{n\ge n_j}k_Q/n\) exceeds the stage fraction \(\theta_j/j\) with probability at most \(2^{-j}\).
Together with the ordinary site schedule this gives \((k_Q+\log n)/m_n\to0\) and \(C_n m_n/n\to0\).
Conditioning on the two projections for the Gaussian transfer fixes constraints from omitted components only.
The independent complementary Gaussian coordinates retain at least \(3s/4\) source directions per type eventually.
For a fixed unit vector some copy has norm at least \(1/\sqrt M\), and the squared output norms add over copies.
This proves the required fixed-vector lower tail despite exact repetitions, and a union over copies gives the upper tail.
The subspace net in (21) fits the resulting exponential bound for small \(c_1\).

The rational filters in (22) have polynomially many occupied grid boxes by the sign estimate, allowing the inverse entries of the similarities as extra parameters.
At \(x=s_d^\downarrow(A)>0\) the \(d\)-th eigenvalue of the filter is \(1/2\), and a representative within \(O(n^{-2})\) has it above \(1/3\).
The representative preserves the span of its first \(d\) eigenvectors, so (21) gives a lower bound for the \(d\)-th singular value of its product with \(G\).
The approximation error times \(\|G\|\) is negligible compared with \(\sqrt{s/n}\).
The scalar inequality \(s^2/(s^2+x^2)\le s/(2x)\) for \(s\ge0\) converts the filtered estimate to (22).
Applying it to the two sides in sequence yields (23) simultaneously in the same \(P\), so taking infima is valid.
Further common compressions intertwine the actions even with different input and output isometries.

Monotonicity bridges the first transfer range to \(R_*m_n\) at a bounded ratio of indices.
Above this point \(l_0\ge m_n\), so only the second exterior range is used.
The entropy of the site sets fits first by choosing \(\xi_*\) small, then the Gaussian column net fits by choosing \(\kappa_0\) small.
For the upper observation test alone, the new omissions \(T\cup[s]\) leave the independent GUE rectangle and absorb all old terms from the removed sites.
At least \(\lfloor n/3\rfloor\) small observation sites and at least \(\xi_*n/2\) of the putative large quotient sites remain.
The latter count gives a positive probability of detecting \(\xi_*n/64\) sites, enough for the same contradiction.
Positive thresholds exclude the other deleted positions also at this linear width.
The second transfer reaches a fixed fraction of \(n\), after which monotonicity suffices.

The transfer failure \(n^{C_4}e^{-c_4s}\) decays faster than any power of \(n\) since \(s/\log n\to\infty\) for both widths.
Fubini and Markov at area \(n^{-2}\) give summable failures on each regular compact set, treating the eventual dimension bounds separately.
Finitely many singular levels per sample have zero area.
The conclusion (2) depends only on the arrays and survives removal of the Gaussian extension.
Since the first source interval belongs to \(E_0\), every admissible width eventually exceeds \(L_n\).
The dyadic use of (3) costs \(O(r\log(en/r)+C_n m_n)=o(n)\) for \(r=\max_a r_a\).
Multiplication of either maximum by the initial determinant modulus gives a norm on restrictions of determinant polynomials of expression degree \(O(n)\), nonzero by the zero perturbation.
The centered exponential bounds upgrade convergence in area to every stated finite local power with the maximum over sheets.
This preserves the common comparison's normalization by \(n\), its limit \(mU_\mu\) and its oscillation criterion.
The empty type list contributes zero logarithm.

### The two finite tests

In (24) phase variation bounds each coefficient by the common rank-one maximum.
Each monomial of bidegree \((k,k)\) in \(x,\overline y\) uses at most \(m_a\) entries per side, and the roots of order \(m_a+1\) separate all its exponents on that support.
Undoing the scaling costs \(m_a^k\) and there are at most \(N_a^{2k}\) monomials for \(k>0\).
The ratio of determinants at one step expands into products of at most \(m_a\) minors of the perturbation.
The conditional Gaussian estimate costs \(O(\log n)\) there and \(O((\log n)^2)\) for all columns grouped by type.
Telescoping uses the updated inverses, and the union of the failures is summable even after the area bound.
Every partial determinant is nonzero over the field almost surely, since the polynomial in the draws is already nonzero at zero draws.
Including \(e_0\) therefore ensures that each determinant times the coefficient vector is nonzero over the field.
Its degree is \(O(n)\) since the additions are independent of the level.
The centered \(L^{2v}\) bound for the normalized difference is \(O(\log n)\), and on the unit disk the good set bounds its centering scalar by the same order.
Hölder therefore costs \(O((\log n)n^{-1/v})\) on the exceptional area.
The two-copy examples agree with this calculation, since a triangular spike shrinks by diagonal similarity and common updates preserve triangularity, whereas off-diagonal pairings can survive in the second coefficient.

For (25) a nonzero eigenvalue survives restriction of the right support in each type to at most \(m_a\) vectors.
After contraction factorization the determinant of order \(D_1\) vanishes at \(-1/\lambda\), so some coefficient has modulus at least \(|\lambda|^k/D_1\).
Fourier extraction on the two separate supports of size at most \(D_1\) bounds every monomial coefficient by \(D_1^kH(Z)^k\).
The two tuples each have \(O(n)\) entries and their contraction factors have entries bounded by one.
This gives \(|\lambda|\le Cn^2H(Z)\) and the upper bound by counting nonzero eigenvalues with multiplicity.
The tested tuples themselves are contractions and scalar phases give the lower bound.
If \(H(Z)=0\), every admissible perturbation determinant equals one.
At \(r=L_n\) the loss is \(O((\log n)^2+(\log n)\log^+ H(Z))\).
Consequently this test suffices at the stated absolute scale and gives the stated necessary detection at a large level, leaving centering essential in general.

### Source scope

I checked the cited project inputs at the uses specified below, including the [array conventions](../../tasks/Yin_T_F0013_v2.md#input-model) and [regular evaluations](../../claims/Yin_C_F0423_v1.md#curve).
The [real quantifier elimination statement](../literature/Cos00/readme.md#ordered-real-field) covers the finite polynomial sections.
The [Carbery–Wright input](../literature/CW01/Yin_U001.md#theorem-eight-q-one) used in the common Gaussian estimate allows complex Hilbert targets on real Gaussian coordinates with a dimension-free constant.
I found no missing substantive source input in this argument.
I used the recorded source statements and checked their applicability, without independently auditing the original external proofs or the entire earlier chain of project results.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Common perturbations](../../claims/Yin_C_F0632_v1.md#statement) | Full hypotheses, (1)–(2), scope of (24)–(25) and oscillation criterion. |
| [Finding](#finding) | [Rank reduction and proof](../../claims/Yin_C_F0632_v1.md#argument) | Whole argument from (3) through the final implications of (25). |
| [Finding](#finding) | [Balanced pair](../../claims/Yin_C_F0632_v1.md#balance) | Orbit closure, small partial traces, all row and column restrictions. |
| [Finding](#finding) | [Physical equations](../../claims/Yin_C_F0632_v1.md#sources) | Both orientations of the projection constraints and middle extraction. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0632_v1.md#observations) | Both weighted frames, algebraic coordinates, recurrence and vector test. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_F0632_v1.md#rows) | One common principal restriction and the fresh row coefficient condition. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_F0632_v1.md#uniform) | Conditional tests, signs, swaps, removal of the regularization. |
| [Finding](#finding) | [Gaussian transfer](../../claims/Yin_C_F0632_v1.md#transfer) | Two simultaneous estimates before the infimum over similarities. |
| [Finding](#finding) | [Large widths](../../claims/Yin_C_F0632_v1.md#large) | Linear width, enlarged omissions and area estimates. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0632_v1.md#assembly) | Dyadic reduction, centering and transfer of the criterion. |
| [Finding](#finding) | [Successive tests](../../claims/Yin_C_F0632_v1.md#bounded) | (24), updated inverses, Fourier coefficients and all local powers. |
| [Finding](#finding) | [Initial inverse](../../claims/Yin_C_F0632_v1.md#initial) | Both bounds in (25) and the two absolute-size implications. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of Moore–Penrose evaluations and normalized weak convergence. |
| [Finding](#finding) | [Common comparison](../../claims/Yin_C_F0628_v1.md#statement) | Realization, level-independent spaces and widths, normalization and weak criterion. |
| [Finding](#finding) | [Common units](../../claims/Yin_C_F0628_v1.md#units) | The selected pure noise pairing (13) on repeated copies. |
| [Finding](#finding) | [Single strict block](../../claims/Yin_C_F0623_v1.md#statement) | Earlier cutoff and its scope for comparison. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Permitted information, size, deterministic schedule and both exterior ranges. |
| [Finding](#finding) | [Orbit method](../../claims/Yin_C_A0833_v1.md#uniformity-in-the-coefficients) | Method of minimizing on a closure only. |
| [Finding](#finding) | [Determinant basis](../../claims/Yin_C_F0570_v1.md#argument) | Bounded coefficients by replacement and passage through increasing truncations. |
| [Finding](#finding) | [Denominator rank](../../claims/Yin_C_F0477_v1.md#arrays) | Nullity divided by array size tends to zero for injective free evaluation. |
| [Finding](#finding) | [Gaussian sources](../../claims/Yin_C_F0623_v1.md#certificates) | Source schedule, conditional projections, stretch and norm estimates. |
| [Finding](#finding) | [Channel actions](../../claims/Yin_C_F0628_v1.md#actions) | Substitution, simultaneous algebra on the diagonal and noise ideal. |
| [Finding](#finding) | [Middle inverse](../../claims/Yin_C_F0628_v1.md#middle) | Upper triangular changes, solvability and kernel filling. |
| [Finding](#finding) | [Visibility estimates](../../claims/Yin_C_F0623_v1.md#spread) | Filtered Gaussian columns, recurrence and scalar Gaussian combinations. |
| [Finding](#finding) | [Minimal pair](../../claims/Yin_C_F0622_v1.md#argument) | Trace observation on a copied affine system over a finite extension. |
| [Finding](#finding) | [Noise quotients](../../claims/Yin_C_F0623_v1.md#active) | Row actions of words with sufficiently many noise letters. |
| [Finding](#finding) | [Finite maps](../../claims/Yin_C_F0622_v1.md#reconstruct) | Determination of the final coordinates by the finite noise row span. |
| [Finding](#finding) | [Two-type estimate](../../claims/Yin_C_F0494_v1.md#statement) | Vector lower bound (2) for the finite maps. |
| [Finding](#finding) | [Omitted columns](../../claims/Yin_C_F0495_v1.md#omissions) | Vector part of the proof with free inputs including extra colors. |
| [Finding](#finding) | [Good rows](../../claims/Yin_C_F0398_v1.md#proof) | Estimate (6) on fresh sublists of each color. |
| [Finding](#finding) | [Restored row](../../claims/Yin_C_F0623_v1.md#row) | Uniformity of (4) at fixed revealed parameters under hypothesis (3). |
| [Finding](#finding) | [Sign count](../../claims/Yin_C_F0409_v2.md#signs) | Polynomially many row patterns and filter boxes. |
| [Finding](#finding) | [Measurability](../../claims/Yin_C_F0583_v1.md#convention) | Polynomial tests and sections in finite dimensions. |
| [Finding](#finding) | [Rational filter](../../claims/Yin_C_F0409_v2.md#filter) | Positive denominator, grid approximation and singular comparison. |
| [Finding](#finding) | [Further projection](../../claims/Yin_C_F0625_v1.md#last) | Motivation for larger omitted spaces only. |
| [Finding](#finding) | [Area passage](../../claims/Yin_C_F0623_v1.md#deletion) | Summable level failures separated from eventual dimension bounds. |
| [Finding](#finding) | [Polynomial norms](../../claims/Yin_C_F0628_v1.md#joint) | Norm on compact restrictions after multiplying by the determinant. |
| [Finding](#finding) | [Local convergence](../../claims/Yin_C_F0506_v1.md#limit) | Convergence in area with uniform centered bounds. |
| [Finding](#finding) | [Repeated spike](../../claims/Yin_C_F0628_v1.md#example) | Triangularization and repeated diagonal blocks. |
| [Finding](#finding) | [Gaussian additions](../../claims/Yin_C_F0628_v1.md#successive) | Conditional draws and determinant ratios. |
| [Finding](#finding) | [Gaussian comparison](../../claims/Yin_C_F0628_v1.md#random) | Estimate (10) for rank one and simultaneous logarithmic widths. |
| [Finding](#finding) | [Products of minors](../../claims/Yin_C_F0628_v1.md#telescoping) | Expansion and conditional comparison of the successive determinants. |
| [Finding](#finding) | [Algebraic norms](../../claims/Yin_C_F0506_v1.md#statement) | Dimension-independent centered estimates at degree proportional to array size. |
