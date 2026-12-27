---
author: Yin
---

# Independent review of the five-square Lindeberg converse

## Finding

At 2026-12-27T22:20 UTC I verified the full [candidate of 2026-12-27T22:16](../../claims/Yin_C_F0837_v1.md#decision-five-squares-candidate) for Yin.
I was an isolated reviewing agent with no role in developing the proof.
I read the fixed candidate, the specified Task and model, the cited support and the necessary comparison and potential arguments, without development material or prior review findings.

**Verdict.** The proof establishes the converse on all five colors for each fixed \(b>0\), including the stated weak and potential implications.
I found no mathematical gap or further condition for acceptance at this scope.
The conclusion within Axis A.1 concerns only the stated family.

### Reduction and moments

The removal of diagonals uses only (D-trunc) and tightness in probability of the off-diagonal singular laws from the expected normalized squared Hilbert–Schmidt norms.
Cutting large singular directions first bounds the factors in the norm comparison, and each exceptional term costs at most the rank of one exceptional factor.
In the band argument the row indicators are independent within each row.
A positive mean band variance gives a positive fraction of rows with the sum of their probabilities bounded below and the largest probability \(O(1/n)\).
For each fixed number of groups one can therefore split the row into disjoint groups whose probability sums are all bounded below.
Independence gives a positive lower bound for the probability of at least one success in every group.
The estimate \(\mathbb E\sum_{i\ne l}|(X^2)_{il}|^2\le n\) follows since distinct intermediate sites have zero cross expectation.
Restricting to rows with squared norms in \((4L^2,R_1]\) then gives the claimed positive mean rank fraction above \(L^2\) by Cauchy–Schwarz and interlacing.
Conditional on this color, the compression of the unweighted sum of the other squares to the large spectral subspace has expected trace at most five times its dimension.
With probability at least one half, the spectral subspace of the compression at values at most twenty retains at least half that dimension.
Choosing \(L\) large for the fixed nonzero signed coefficient forces mass outside the compact target on the corresponding side.
This verifies band exclusion without a coefficient test or fourth moments.

The expected number of entries above \(R\) in modulus divided by \(n\) is at most \(R^{-2}\) in each color after diagonal removal.
Combining this with band exclusion allows one decreasing cutoff for all five letters.
Deletion costs vanishing rank fraction in probability and the removed means have squares bounded by removal probabilities divided by \(n\).
The resulting comparison preserves the mean weak limit.

For each equality pattern the factor \(n^{v-1-l}(2\eta_n)^{h-2l}\) also holds with the root fixed, since precisely one site is then prescribed.
The length-eight bound gives uniform integrability through order three for the truncated outputs.
On a surviving tree the two traversals of each edge are opposite, and coinciding labels in the unrestricted tree sum cost \(O(1/n)\).
The four-step contributions are \(r_j^2,S_jr_j\).
Of the five six-step contours, the root with three children and the root with one child having two children give the stars.
Each other contour gives the path average \(\langle r_j,S_jr_j\rangle\).
In the cyclic expansion of \(Y_j^3\) the three path terms cancel against the three terms with one deterministic factor and the coefficient of \(E r_j^3\) is \(2-3+3-1=1\).
This verifies (1) for arbitrary pseudovariances.

### Moment constraints and pair estimates

A singleton centered color vanishes by conditioning, also with interspersed deterministic factors.
The free centered square has second and third moments both equal to one, so the signed target moments about \(4-b\) are \(0,4+b^2,4-b^3\).
The first gives \(E S-E f\to0\).
On a subsequence with common limiting mean \(m>0\), the variance lost from the random factors divided by \(m\) is \(2-r+2b-x\).
It equals \(V=w+x-2y\), giving (2).
For the third moment the single deterministic insertion contributes
\(3L/m-3V-3(1+b)(y-x)\) to the normalized difference because \(S+bf=T+(1+b)f\).
Adding the equal-color terms gives the scalar part \(3-3r-3b^2+3bx-3V-3(1+b)(y-x)\), which reduces to (3).
All mean replacements in these formulas incur vanishing errors by boundedness.

Orthogonality on the product of two uniform sites gives the stated remainder norms and the cross term \(2my-m^2\) before the remainder pairing in \(E_{il}DH\).
Nonnegativity and Cauchy–Schwarz give (4).
For (5), subtracting the projection onto functions of the second site from the \(Q_j\) costs exactly \(mB/4\) in summed squared norms.
The remaining bound is \(m-(2mw-m^2)/4-mB/4=mA/4\).
The inequality \((\sqrt F-\sqrt e)^2\le K\) yields both \(F\le4(K+3e)/3\) and \(\sqrt{eF}\le e+\sqrt{eK}\).
Using \(2\sqrt{eK}\le3e+K/3\) gives the stronger \(A\le8(r_*-r-t)/3\).
Consequently \(m\le2r\le3/2-m/8\), \(mF\le2m-3m^2/2\) and \(V+t\le2+r-e\), as needed in (6).

### Third moment difference

The pair density \(D/m\) in (7) uses the exact mean of \(S\) at finite size before passage to limits.
The second moment of the sum of the two endpoint values is \(2(E S v^2+\langle v,Dv\rangle)/m\) in the limit.
This proves (7) by variance, requiring only entrywise nonnegativity.
The other weighted squares use total weight \(m\) for \(S\) and for the collection of \(d_j\), and \(0\le f\le b\) gives the two cubic losses totaling at most \(2bmx\).

For (8) the factor paired with \(Q_j(i,l)-q_j(l)\) is \(T(i)q_j(l)\), with summed squared norm \(m^2VB/4\).
The removed contribution vanishes with \(ET\).
The terms independent of \(R_H,R_D\) in \(\langle T,Hf\rangle,\langle T,DS\rangle,\langle v,Dv\rangle\) are respectively \(m^2(y-x),m^2(w-y),-m^2(w-3y/2)-m^3/4\).
The \(H\) remainder uses \(\|f-m\|_2^2=mt\) in the limit.
Substituting \(S-m=T+(f-m)\) and \(v-Ev=T-(f-m)/2\) gives the three \(R_D\) coefficients \((-1,7,-1)/4\).
Product-space Cauchy–Schwarz therefore gives all three error terms with the stated factors.

For an independent expansion of (9), put \(a=2-r+2u\), so \(w-3y/2=a+y/2\) and \(b=x+u\).
The coefficient of \(y\) is \(2a-3(1+b)+17m/4\), and the quadratic coefficient is \(5/4\).
After removing \(P(r,m)\) the part independent of \(y\) is
\[
 (10-8r)u + m(3u/2-t)+5u^2+t^2-2tu .
\]
Here \(5u^2+t^2-2tu=(2t+e)^2+4eu\), verifying the collection.
The potentially negative \(ty\) term is covered by \((2t-y/2)^2+y^2\) since \(2r\le1+m\) and \(y\ge0\).
Also \(10-8r-m/2\ge4\).
After completing the square in \(\sqrt e\), the test for the coefficient \(15/4\) reduces to \((m-31/32)^2+63/1024>0\).
The subsequent square completions in \(\sqrt t\) and \(\sqrt{r_*-r}\) cost \(49mFV/240\) and \(3mFV/28\), using \(\partial_r P\le-7/2\).
The combined coefficient after \(V\le11/4\) is \(5753/6720<7/8\).
Substitution of \(r_*\) and \(J\) yields the candidate's last bound, at least
\[
 \tfrac{11}{16}(1-\sqrt{2/3})+\tfrac{15}{64}m>0.
\]
This covers \(m=4/3\) and vanishing remainder bounds without division by them.
The branch \(m=0\) needs no normalization.
Since \(b>0\), vanishing of the two means forces every \(m_j\to0\), and the original tail at each fixed threshold is eventually at most \(n(m_j-1/n)/(n-1)\) in (L-off) units.

### Modes and sources

The cited selfadjoint comparison applies under (L-off) and (D-trunc), with independent row groups within a size giving summable concentration for bounded variation tests by bounded rank changes.
Thus every coupling gives its own almost sure event, while convergence in probability already gives convergence of means by bounded testing.
Permutations preserve the hypotheses, and an invertible complex affine output acts by pushforward in both models.
The centered kernel obtained by subtracting \(\log^+|y|\) is bounded and continuous in every finite disk \(L^q\).
Subtracting its unit disk average is continuous on a disk containing both disks and cancels that scalar, giving precisely the centering in the candidate.
Boundedness gives convergence in all positive finite moments, and integer radii and exponents suffice for simultaneity.
The cited ordinary potential argument supplies the scalar convergence and uniform integrability under the extra raw diagonal bound.
Conversely local \(L^1\) convergence in probability gives vague convergence of means by testing the distributional Laplacian, hence weak convergence since the target has mass one.

I checked the cited mathematical inputs at their uses and found no unresolved source issue.
The two-moment example has \(b=4(1-r^2)>0\) in its own notation and compares limiting probabilities, so its matching mean and variance impose no exception to the converse.
Its construction and the earlier pair decomposition serve as comparisons.
No claim of priority or completion of the broader Task is assessed here.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0837_v1.md#statement) | All five letters for every fixed \(b>0\), permutations, affine outputs and all stated modes. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_F0837_v1.md#moments) | Reduction, uniform integrability, tree enumeration and centered moments. |
| [Finding](#finding) | [Balances](../../claims/Yin_C_F0837_v1.md#balances) | Exact signs, normalization and limiting second and third moments. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_F0837_v1.md#pairs) | Orthogonality, inequality (4), color differences and bounds (6). |
| [Finding](#finding) | [Paths and stars](../../claims/Yin_C_F0837_v1.md#third) | Pair weights, cubic terms and all remainder bounds in (7) and (8). |
| [Finding](#finding) | [Positivity](../../claims/Yin_C_F0837_v1.md#positive) | Expansion, constants, boundary cases and return to the original tails. |
| [Finding](#finding) | [Axis A.1](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Polynomial-specific off-diagonal necessity only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (D-trunc) and (L-off). |
| [Finding](#finding) | [Two-moment example](../../claims/Yin_C_F0823_v1.md#five) | Coefficient and matching limiting moments. |
| [Finding](#finding) | [Pair decomposition](../../claims/Yin_C_F0823_v1.md#argument) | Projection onto both site coordinates. |
| [Finding](#finding) | [Band argument](../../claims/Yin_C_F0537_v1.md#tails) | Diagonal removal and large spectral subspaces from fixed bands. |
| [Finding](#finding) | [Square colors](../../claims/Yin_C_F0537_v1.md#squares) | Compression, common cutoff and preservation of mean weak convergence. |
| [Finding](#finding) | [Modes](../../claims/Yin_C_F0537_v1.md#modes) | Transfers using the five-square mean converse. |
| [Finding](#finding) | [Diagonal comparison](../../claims/Yin_C_F0397_v2.md#weak) | Mean law comparison before imposing (L-off). |
| [Finding](#finding) | [Selfadjoint comparison](../../claims/Yin_C_F0397_v1.md#weak) | Rank and norm estimates and weak sufficiency under every coupling. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Local norm continuity and change to unit disk centering. |
| [Finding](#finding) | [Ordinary potentials](../../claims/Yin_C_F0393_v1.md#statement) | Ordinary disk norm convergence and moments under bounded average raw diagonal second moments. |
