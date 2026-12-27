---
author: Yin
---

# Independent review of the Lindeberg converse for four positive squares and one negative square

## Finding

At 2026-12-27T22:25 UTC I independently reviewed the entire [weighted converse](../../claims/Yin_C_F0838_v1.md#statement) in the version submitted at 2026-12-27T22:22 UTC.
I was an isolated reviewing agent outside the proof development.
I took the fixed candidate first, then checked the earlier argument and the linked array and convergence inputs below.
I consulted no development discussion, author defense or prior review record.

**Verdict.** The proof establishes the stated converse and mode implications for every fixed \(a_1,a_2,a_3,a_4,b>0\).
I found no mathematical gap or unresolved source requirement for this claim.
This finding covers only the specified family within Axis A.1.

### Reduction and moments

Erasing the diagonals costs a small norm and a negligible rank fraction by (D-trunc).
The expected normalized squared Hilbert–Schmidt norms of the off-diagonal inputs are bounded, so cutting their large singular directions first justifies polynomial comparison.
If a fixed band retained positive variance, a positive fraction of rows would each have a probability bounded below of containing any prescribed fixed number of band entries.
Indeed the probabilities have sum bounded below and maximum \(O(1/n)\), so one can use disjoint groups of independent trials.
For each fixed \(L>0\), retaining rows with squared norm between \(4L^2\) and a sufficiently large constant gives expected count of order \(n\).
The compression of the square to these rows has expected squared Hilbert–Schmidt norm \(O(n)\) by the centered two-step path calculation off its diagonal.
Cauchy–Schwarz and interlacing therefore give expected dimension of order \(n\) above \(L\) in absolute value for that input.
Conditionally on the selected input, with probability at least \(1/2\) there is a further subspace of at least half the dimension on which the other four inputs have bounded total squared norm on unit vectors.
The signed quadratic form there exceeds the compact target for large \(L\), since the coefficient of the selected square has fixed nonzero modulus.
This rules out each band without a coefficient comparison.

The large-entry count divided by \(n\) now tends to zero in mean at a common slowly decreasing cutoff, using the \(R^{-2}\) count bound above \(R\).
The squared centering error per entry is bounded by the removal probability divided by \(n\).
Thus the same mean weak law holds after truncation and centering.
For words through length eight, the bound \(n^{v-1-l}(2\eta_n)^{h-2l}\) follows by counting labels and using the second moment once per distinct colored edge.
Only doubled trees survive, with opposite traversals and hence no pseudovariance condition.
This gives bounded fourth output moments and uniform integrability for the first three.
For one color with complementary table \(K\) and row sum \(k\), the two rooted four-step weights sum to \(k^2+Kk\).
The two stars and three paths in the averaged sixth moment give \(2E k^3+3\langle k,Kk\rangle\).
Cyclic centering by \(\operatorname{diag}(k)\) thus gives \(Kk\) on the diagonal of the second moment and \(E k^3\) in the third trace moment, up to \(o(1)\).
Mixed products through degree three with a singleton centered color vanish by independence.
The free centered second and third moments are \(\sum a_j^2+b^2\) and \(\sum a_j^3-b^3\), respectively.

### Normalization and pair estimates

The first moment balances the two lost masses.
If the common limit is positive, writing \(M=\sum a_jp_j\) and \(N=\sum a_j^2p_j\) before rescaling gives \(N>0\).
Scaling by \(M/N\) makes both new sums \(M^2/N=m\), with the negative coefficient scaled too.
This is a fixed change along the chosen subsequence, even if some \(p_j=0\).
One can take limits of the finitely many bounded averages after forming each decomposition and probability at finite size.
The second centered moment gives \(mV=m(2-r)+m(2b-x)\), whence (2).

The identity \(2E d_j^2=\|D_j\|_2^2+m_j^2-\|R_{D_j}\|_2^2\) gives \(2r\le1+m\) because \(\sum\|D_j\|_2^2\le m\).
Cauchy–Schwarz gives \(\|D\|_2^2\le4m\), even when individual weights exceed one.
The residual bounds \(mF,me\) for the squared norms and \(\langle D,H\rangle\ge0\) yield (4).
For (5), subtract \(mB/4=\sum E q_j^2\) from \(\sum\|D_j\|_2^2-\|D\|_2^2/4\) and use \(\|D\|_2^2\ge2mw-m^2\).
This gives the upper bound \(mA/4\).
In particular \(A,B,F,e,t\) are nonnegative.
With \(K_0=2r-m-4t-3e\), (4) gives \((\sqrt F-\sqrt e)^2\le K_0\).
It follows that \(F\le4(2r-m)/3\) and
\[
 A\le2-3r-2t-e+\sqrt{eK_0}\le\tfrac83(r_*-r-t).
\]
Here \(2\sqrt{eK_0}\le3e+K_0/3\).
Thus \(m\le2r\le2r_*\) implies \(m\le4/3\), and the bound on \(F\) gives \(mF\le J\le2/3\).
Since \(K_0\ge0\), (2) also gives \(V+t\le2+r-e\le11/4\).

### Third moment and covariance terms

In the target minus truncated third moment the purely random positive terms change from the expression underlying (3) by
\[
 3\left(\sum a_j^3p_j-m\right)-3\left(\sum a_j E d_j^2-mr\right)=3m(s-d).
\]
The term with one deterministic factor has positive sign in this difference.
The change from \(-d_j\) to \(-a_jd_j\) in the weighted second moment diagonal contributes \(-3m\operatorname{Cov}_*(a,T_0)\), since \(E_*a=1\) and the site constants pair to zero with \(T\).
The negative color contributes \(-3b^2m+3bmx-E f^3\) from its random cube.
Using (2) gives exactly (3) plus (11) after division by \(m\).

I checked (8) with the weighted tables.
The terms without residuals in \(3L-\langle v,Dv\rangle\) give
\(m^2[3(w-y)/4+3(y-x)+w-3y/2]+m^3/4\).
The \(Q_j q_j\) terms use (5) since \(ET\) tends to zero.
The \(H\) residual acts on \(f-Ef\), and the \(D\) residual has coefficients \((-1,7,-1)/4\) on the \(T,T\), \(T,f-Ef\) and \(f-Ef,f-Ef\) pairings.
Cauchy–Schwarz gives the three error terms of (8) with their displayed constants.

The retained second moments under the weighted edge law are
\[
 E_* c^2=\sum E d_j^3/m,\qquad E_* f_0^2=E S f^2/m,\qquad
 2E_*\bar v^2=(E S v^2+\langle v,Dv\rangle)/m .
\]
Subtracting the corresponding squared means with the factors in (12) recovers exactly the three variances there.
Symmetry permits replacing \(v_0\) by \(\bar v\) in its covariance with \(a\).
Combining the cost \(9s/8\) for this covariance with \(\operatorname{Var}_*c\ge2d-s\) leaves \(7s/8-d\) before the \(f_0\) terms.
Multiplying the row bound by \(a_j\) and summing gives \(2(d+r)\le1+s+m\), since \(\sum a_jm_j^2\le m\sum a_jm_j=m^2\).
The remaining expression is bounded below by
\[
 -Z/2+\tfrac38(\sqrt s-2\sqrt Y)^2-\tfrac34Y .
\]
As \(Y\le y(b-y)\), (13) follows, including zero variances.

### Strict lower bound and conclusions

Expanding the polynomial before (9) with \(w=2-r+2u+2y,\ b=x+u,\ x=m+t\) gives (9).
In particular the quadratic terms \(5u^2-2tu+t^2\) equal \((2t+e)^2+4eu\).
After (13) the terms grouped with \(y\) and \((2t+e)^2\) dominate
\[
 (2t-7y/8)^2+15y^2/64+(y-m/4)^2-m^2/16 .
\]
The linear terms dominate \(G(t+e)\) by \(r\le r_*\).
Absorbing the \(e,t\) cross term leaves at least \(15t/4\), since
\(G(G-15/4)-99m/16=(m-31/32)^2+63/1024\).
Minimizing in \(\sqrt t\) then costs at most \(49mFV/240\).
The derivative of \(P-Z/2\) is \(-7+6r-7m/4\le-5/2\).
Using \(A\le8(r_*-r)/3\) and \(B\le F\), minimization in \(\sqrt{r_*-r}\) costs at most \(3mVF/20\).
The total coefficient after using \(V\le11/4\) is \(187/192<1\).
Substitution of \(r_*\) and \(J\) leaves \(15/16-5m/32-49m^2/256-11\sqrt J/16\) as a lower bound.
The final square estimate has slack \((\sqrt J-11/16)^2/2+7/512\).
The resulting quadratic has discriminant \(-51/256\) and minimum \(51/572>0\).
This also covers \(J=0\), with no division by a residual norm.

Consequently no subsequence has positive limiting mass.
For \(m=0\) positivity of all original coefficients forces every deficit to vanish without rescaling.
The fixed-threshold (L-off) average is eventually at most \(n/(n-1)\) times the corresponding original pair deficit, including the harmless diagonal contribution.
The argument applies along deterministic subsequences and after permuting letters.
An invertible complex affine change pushes the spectral laws forward and back.

Under (L-off), variance replacement on doubled trees and summable bounded-rank row concentration give almost-sure weak convergence under every coupling.
Conversely convergence under one coupling or in probability gives mean weak convergence by bounded testing.
After subtracting \(\log^+|y|\), the logarithmic kernel is bounded and continuous as a map of \(y\) into \(L^q(D_R)\) for every \(0<R<\infty\) and \(1\le q<\infty\).
Subtracting the unit disk average cancels that scalar and is continuous on a disk containing both disks.
This gives simultaneous local convergence by integer radii and exponents, and all positive finite error moments by boundedness.
With bounded average raw diagonal second moments the linked pathwise power estimate for any \(0<r<1/2\) controls the removed scalar almost surely.
The bounded mean first absolute spectral moments then bound every higher moment of the scalar by Jensen's inequality and \((\log^+ x)^p\le C_p(1+x)\) for \(p\ge1\).
This gives uniform integrability for each desired power of the error.
In either case local \(L^1\) convergence in probability implies mean weak convergence by distributional Laplacians and the unit mass of the limit.
No ordinary-potential sufficiency under (D-trunc) alone is needed.
The source checks cover the project arguments at these uses, with no separate external theorem needed for the weighted extension.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Weighted terms](../../claims/Yin_C_F0838_v1.md#statement) | All strictly positive fixed coefficients, array assumptions and every inherited conclusion. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0838_v1.md#normalization) | Truncation, subsequence rescaling, moment constraints and pair estimates. |
| [Finding](#finding) | [Covariance](../../claims/Yin_C_F0838_v1.md#covariance) | Third moment corrections and all retained variances in (11)–(13). |
| [Finding](#finding) | [Positivity](../../claims/Yin_C_F0838_v1.md#positive) | Revised scalar bound, contradiction and transfer to the original arrays. |
| [Finding](#finding) | [Axis A.1](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Necessity per active letter for this family only. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (D-trunc), (L-off) and coupling conventions. |
| [Finding](#finding) | [Five squares](../../claims/Yin_C_F0837_v1.md#statement) | Inherited hypotheses, weak and potential implications and transformations. |
| [Finding](#finding) | [Tree calculation](../../claims/Yin_C_F0837_v1.md#moments) | Truncation, integrability and centered tree moments. |
| [Finding](#finding) | [Moment identities](../../claims/Yin_C_F0837_v1.md#balances) | Signs, scaling and the common terms in (2)–(3). |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_F0837_v1.md#pairs) | Weighted applicability of all bounds (4)–(6). |
| [Finding](#finding) | [Three edges](../../claims/Yin_C_F0837_v1.md#third) | Path terms, remainders and estimates (7)–(8). |
| [Finding](#finding) | [Polynomial bound](../../claims/Yin_C_F0837_v1.md#positive) | Expansion (9), square completions and vanishing deficits. |
| [Finding](#finding) | [Band argument](../../claims/Yin_C_F0537_v1.md#tails) | Diagonal removal and positive spectral mass from a surviving band. |
| [Finding](#finding) | [Square truncation](../../claims/Yin_C_F0537_v1.md#squares) | Spectral subspace, common cutoff and centering. |
| [Finding](#finding) | [Modes](../../claims/Yin_C_F0537_v1.md#modes) | Transfers after mean necessity, independent of the earlier coefficient test. |
| [Finding](#finding) | [Selfadjoint comparison](../../claims/Yin_C_F0397_v1.md#weak) | Rank and norm comparison, tree replacement and concentration under arbitrary couplings. |
| [Finding](#finding) | [Ordinary potentials](../../claims/Yin_C_F0393_v1.md#statement) | Power bounds and disk error moments under bounded average raw diagonal second moments. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Bounded kernel, unit disk centering and scalar correction. |
