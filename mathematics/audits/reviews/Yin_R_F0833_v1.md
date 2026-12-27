---
author: Yin
---

# Independent review of the sharp marked ranks for the two kernel equations

## Finding

At 2026-12-27T21:21 UTC an isolated agent for Yin reviewed the complete [candidate](../../claims/Yin_C_F0829_v1.md#statement) dated 2026-12-27T21:18 UTC.
The reviewer had no part in developing the proof and received the fixed candidate, its listed inputs and applicable rules without prior review findings or development discussion.
I checked the algebra and probability arguments directly and the fixed inputs at the interfaces listed below.

**Verdict.** The proof establishes the four rows of the rank table for each mark separately and every fixed \(t>0\), both universally and on the entire eventual Bernoulli support.
It also proves the stated inverse power lower bound for failure and the stronger dimension obstruction at \(p=7\log n/(64n)\).
I found no gap requiring repair.

### Ranks and determinant

Undoing the row scaling multiplies the weighted left kernel columns by a second \(S_t^{-1}\), giving \(L_t\), and leaves the input constraints unchanged.
This is an invertible constant change of rows, including in the shear identity after conjugating the left shear.
The sum of coefficients five and six isolates the \(Y\) slot, so the first row and column units of the numerator lie in the coefficient span.
Together with the invertible scalar substitution for the denominator these give the cited single strict nonconstant type.
Thus (R) would use the actual middle rank.
The two difference slots have independent rows and columns, and the extra \(X\) entry lies in their first row.
The \(Y,Z\) slots add one rank each when present.
Among marks nine through twenty-five only the fifteenth and twenty-fourth share a row or column with \(Y\).

In the construction, the imaginary parts for the Schur complement and its adjoint force \(\Gamma' u=0\) on their kernels and \(\Gamma' u_\ell\to0\) for any approximate unit null sequence.
The latter would force \(\Delta_i u_\ell\to0\), contradicting \(\Gamma(s)^*\Gamma(s)\ge2I\).
The two lower bounds give a closed dense range and bounded inverse at the free tuple.
The appended equations have identity diagonal and use \(X'=X\) on \(\ker\Gamma\), with no occurrence of the marked letter in \(X'\).
They give \(L_t\) through \(F_L\), while \(V^*F_R\) gives the right kernel constraint.
Counting the two rank-one \(\Delta_i\) entries when present, the added \(Y\) entry and the possible \(Z\) entry yields the proposed upper bounds with zero shears.

At finitely many equal-nullity points one can choose lists simultaneously transverse since each bad determinant cuts out a proper algebraic set in the lists.
In the expanded border the first equation eliminates the added unknown and the complement of \(\ker N_L\).
The last constraint and projection onto \(\operatorname{ran} N_R\) eliminate the last original unknown.
Their nonzero factors, as well as coordinate factors for the bases, are independent of \(z\).
The remaining determinant agrees by the two shears with the constrained middle determinant, whose denominator equations give \(T_t\).
This gives a nonzero constant multiple of \(\det(R_t-z)\) at each sample even for identities holding almost everywhere in the level.

The coefficient of \(x\) has rank \(h_j\) over \(\mathbb C(z)\) by tensoring with a rank-one site matrix.
Multilinearity bounds the determinant degree by \(h_j\).
An extra left null direction and an extra right null direction at zero can annihilate the respective lists.
The resulting row and column intersect in the identically zero block in the first block row and the last original block column.
Every surviving determinant term therefore uses two distinct factors divisible by \(x\).
After division the coefficients of \(z^m,z^{m-1}\) at infinity still have the reduced degree bound in \(x\).
At positive samples their negative ratio recovers the unnormalized trace with nonzero denominator.
This avoids any regularity assumption on the bases across samples.
For a reduced trace \(P/Q\) of degree \(D\), a linear relation in the interpolation matrix would give \(A Q+B P=0\) at \(2D\) regular points with \(\deg A,\deg B<D\).
The left side has degree at most \(2D-1\), and coprimality then forces \(A=B=0\).

### Numerical identities on the two lines

Substitution in the reference solution gives \(CT_0B=C_A A^\dagger B_A+d_0(B_6-YG)+eB_7+fB_8\).
Also \(CT_0L_t/t=-d_0h-d_0Y(I+Z^2)Yh+(e-fZ)Yh\).
The source correction multiplies this last expression by \(t(b+h^*YG)/g\) with positive sign in \(R_t\), giving (3).

For the first eight marks, \(24C_8=4I+3J_2\) cancels the other letters at zero.
For nonzero \(x\), \(G=0\), \(d_0=J_2+PX/x^2\), and \(u^*C_8e_2=1/8\).
These give the stated \(1/x^2\) term and the signed \(\eta x^2/8\) in the correction.
At a root of \(g\) the remaining parenthesis is \(-1/t+\eta x^2/8\).
For \(\eta^2=1\) the discriminant of the monic quadratic in \(x^2\) is \(-3-4/t\), so this cannot vanish.
The degree is four or six, with the additional saving of two in the determinant bound because the kernel jumps at zero.
Thus \(h_j\ge6\) or \(8\), respectively.

On the other lines the base sum through letter twenty-four is \(24I\), and \(v^*(I+Z^2)v=3\).
At least one of \(G,d_0\) vanishes identically, giving (4).
I obtain the slopes of \(\operatorname{Tr}D_0\), in consecutive groups \(9\), \(10\)–\(14\), \(15\)–\(17\), \(18\)–\(22\), \(23\)–\(25\), as
\[
  2,\quad (-1,-2,-3,-2,-2),\quad (0,-2,-1),\quad
  (0,-2,-2,-2,-2),\quad(0,0,-2).
\]
Indeed \(C_A A^\dagger\) has blocks \(P,I,2I-P,I,I\) and \(A^\dagger B_A\) has blocks \(0,I,I,I,I\).
For the cubic coefficient divided by \(3tc^2\), the changes at \(16,17\) add \(4/3,-2/3\) from \(G\).
At \(18\)–\(23\) the changes subtract \(1,0,-1,0,0,2\) from \(d_0\).
These give every table entry, including the two zeros.
At \(x^2=-(1+t)/(3tc^2)\), dividing (4) by \(x\) gives \(-(4+t)/3,(2+5t)/3\) at \(16,17\) and \(1+2t,t,-1,t,t,2(1+t)\) at \(18\)–\(23\).
Elsewhere \(bw\) is \(1+2x,1-2x,1+3x,1-x\) at \(10,15,24,25\), respectively, and one at the other marks in this case.
The factor \(tc\,bw\) is nonzero at both imaginary roots, also for \(c=-24\).
Hence there is no cancellation and the degrees are two at \(15,24\) and three elsewhere in this group.

### Support and probability

All base degrees after multiplication by 48 are even on the diagonal and at most 96, and the increments are even and at most 24.
The two equal-degree graphs have 46 shared neighbors per vertex and two additional neighbors each.
Their difference on nonconstant frequencies is invertible since \(127\) is coprime to three.
The complete bipartite addition acts by \(127J_2\) on the indicators and vanishes on their orthogonal complement.

Writing each centered letter as \(a(A_i+pI)-ap\mathbf1\mathbf1^*\) shows that the common subtraction costs at most the order \(q\) of an outer pencil in rank.
The weak singular limit applies since the normalized variances are \(1/n\), the entries are uniformly \(o(1)\), and free injectivity excludes a zero atom.
Thus one can fix the comparison graphs simultaneously for both pencils.
In each witnessing minor the lowest power of \(p\), followed by the lowest power of \(a\) at that order, dominates along the sequence since \(p=o(a^K)\) for every fixed \(K>0\).
The comparison gives \(d_{\rm pad}\ge k_{\rm pad}-M/4-q\).
A null direction in the discarded space of one copy would then give nullity at least \(k_{\rm pad}+3M/4-2q>k_{\rm pad}\) for the repeated modified configuration.
This excludes such directions for both square pencils and their adjoints.
The true kernels also lie in the retained space.
The common complementary determinant cancels since the difference stack there is injective, so \(Q^\perp\) is invertible.
Only the determinants need agree after restriction.
The retained site space is fixed across the samples and includes all padding, which preserves the rank-one line and the extra nullity at zero in the first test.

In the block diagonal comparison the common correction has bounded rank and norm \(O(ap\sqrt n)\).
It leaves all differences, \(Y,Z\) and \(A^\dagger\) unchanged.
The padding normalization ratio is \(\sqrt{(n-m_0)/n}\), and the nonzero singular values of the other difference stacks are fixed positive constants times \(a\).
The cited bounds thus give \(\|A^\dagger\|\le n^{o(1)}\) in probability.
With a common orthonormal kernel basis, write \(H_i=I_k+tV_i^*V_i\) for the two Gram matrices.
Then \(H_1^{-1}-H_2^{-1}=H_1^{-1}(H_2-H_1)H_2^{-1}\), with both inverses contractions.
Expanding the finite products therefore gives bounded rank and norm \(n^{-1/2+o(1)}\) for the output error.
The trace costs only the rank times this norm, independently of the padding dimension.

Subtracting the fixed complementary trace preserves interpolation degree.
The comparison determinant is rational in \(a\) with nonzero value at \(1/48\), so its leading Laurent term near zero bounds it below by an inverse power of \(\log n\).
Its fixed order is at most twelve and the entries grow at most polylogarithmically.
The trace errors preserve nonsingularity with probability tending to one.
For each such padding at least one of the finite patterns must fail.
Independence gives a conditional lower bound by the minimum pattern probability, at least \(n^{-C'}\) from the fixed number of successes and \(O(n)\) failures.
Integration and a possible increase in the exponent give the claimed bound for all sufficiently large sizes.

Finally, for the special \(p\), the seven-letter isolate count has mean asymptotic to \(n^{15/64}\) and relative variance \(O(n^{-15/64}+p)\).
Internal marked edges there cost \(O(p n^{30/64})=o(1)\) on typical sizes.
The cited parity result and \(O(n^{1/8}np^2)=o(1)\) expected incidences of joint successes identify the kernel dimension with the exterior binomial count up to an event of probability \(o(1)\).
Its conditional success probability is asymptotic to \(n^{-7/64}\), giving variance of order \(n^{1/8}\).
Integrating the characteristic function bound using \(\sin(|\theta|/2)\ge|\theta|/\pi\) gives maximal atom \(O(n^{-1/16})\).
Triangularity gives \(h_j\ge r_j+\operatorname{rank}(N_L)_j+\operatorname{rank}(N_R)_j\), so (R) makes the outer nullities measurable before the marked letter is revealed.
Even a list of \(o(n^{1/16})\) guesses then succeeds with probability \(o(1)\).

**Sources and limits.** The linked fixed results supply the stated inputs with matching hypotheses.
I found no missing substantive source for the new argument.
This review takes those inputs at the checked interfaces and does not re-audit their upstream proofs.
The probability bounds use only single-size laws.
For the remaining marks an inverse power lower bound may be summable.
The proof leaves other matching conditions, changed middle pencils and the almost sure spectral question at weight one open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0829_v1.md#statement) | All marks separately, fixed positive weight, universal and Bernoulli conclusions. |
| [Finding](#finding) | [Ranks and construction](../../claims/Yin_C_F0829_v1.md#argument) | Middle ranks, kernel changes, free invertibility and upper bounds. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_F0829_v1.md#degree) | Border, double zero, level coefficients and finite interpolation. |
| [Finding](#finding) | [Lines](../../claims/Yin_C_F0829_v1.md#lines) | Both test tuples, all coefficients, poles and reduced degrees. |
| [Finding](#finding) | [Support](../../claims/Yin_C_F0829_v1.md#support) | Graphs, exclusion of complementary kernels, trace stability and pattern probabilities. |
| [Finding](#finding) | [First eight](../../claims/Yin_C_F0829_v1.md#first-eight) | Conditional counting and obstruction under (R). |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite pseudoinverse convention only. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_F0821_v1.md#statement) | Real letters, normalization and weighted denominator. |
| [Finding](#finding) | [Reference](../../claims/Yin_C_F0821_v1.md#reference) | Left and right kernels and correction of the source. |
| [Finding](#finding) | [Changes](../../claims/Yin_C_F0660_v1.md#statement) | Dimensions, level-independent bases, two shears and (R). |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0660_v1.md#shearproof) | Transverse lists and determinant factors. |
| [Finding](#finding) | [Indicators](../../claims/Yin_C_F0660_v1.md#indicator) | Fixed coefficients and identities almost everywhere in the level. |
| [Finding](#finding) | [Other tests](../../claims/Yin_C_F0660_v1.md#options) | Scope excluded from the obstruction. |
| [Finding](#finding) | [Strict type](../../claims/Yin_C_F0804_v1.md#statement) | Strict expansion and nonconstancy for the longer chain. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_F0804_v1.md#parity) | Mismatch isolates and kernel dimension at the special probability. |
| [Finding](#finding) | [Free Gram estimate](../../claims/Yin_C_F0740_v1.md#pencil) | Four normalized pair differences and lower bound after rescaling. |
| [Finding](#finding) | [Singular limit](../../claims/Yin_C_F0477_v1.md#arrays) | Sublinear nullity for the two fixed freely injective affine pencils. |
| [Finding](#finding) | [Inverse bounds](../../claims/Yin_C_F0826_v1.md#inverse) | Padding letter norms and subpower bound for the inverse of the stack on its range. |
| [Finding](#finding) | [Solution maps](../../claims/Yin_C_F0826_v1.md#tests) | Block inverse formula and weighted Gram correction. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_F0822_v1.md#single) | Outstanding spectral criterion at weight one only. |
