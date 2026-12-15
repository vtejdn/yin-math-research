---
author: Yin
---

# Independent review of the exterior probability bound on a fixed central cube

## Finding

At 2026-12-15T20:48 UTC I independently reviewed the statement and complete proof of the [F0445 v1 candidate dated 2026-12-15T20:46 UTC](../../claims/Yin_C_F0445_v1.md#decision-capture-candidate) for Yin.
I worked in an isolated Codex context outside proof development, without proposer discussion or defenses.
I formed my initial findings from the candidate, its mathematical inputs, the Task scope and applicable rules before comparing earlier reviews of the inputs.

The proof establishes existence of the inverse at the center and the strict bound (2) under the stated uniform hypotheses.
The probability is the mass of the intersection in the original exterior product law.
The proof supplies no lower bound on the occurrence of a suitable cube or on the number of usable sites in the Wigner model.
This is an intermediate result for Axis A of F0012.

### Parameters, cofactors and conditioning

The choice of \(k_0\) uses only \(a,\nu\), and the choice of \(\eta\) can then use \(\eta_{k_0}\) and \(u=s/2\).
F0438 permits choosing \(m_0,\lambda,\varepsilon\) before the probability exponent and row and weight bounds.
Thus \(\rho\) can also precede all those bounds, \(m\) and \(r_*\).
All later constants for F0438 can be fixed from the uniform hypotheses before selecting a configuration.

Each entry of \(J\) is bounded by the normalized exterior power of order \(n-2\), so even a factor \(n\) in passing to operator norm preserves the rate.
The order \(n-1\) gives the bound for \(d\).
The off-diagonal norm test bounds \(b_0,c_0\) by \(n^2\), and single-corner differences bound each increment by \(2n^2\).
At the center, the scalar lower bound on \(|c|\) in the disk test together with regularity at \(j\) gives \(|c y_j w_j|\ge e^{-o(n)}\).
The \(jj\) entry of (2) there gives the same lower bound for \(|d|\), hence \(H=J/d\) exists.
The adjugate column and row at \(j\) have exterior parts \(-Jc_0\) and \(-b_0J\) after division by \(L\).
Their entries at \(i\) are \(c y_i w_j\) and \(c y_j w_i\) up to \(e^{-an}\), with ordinary transpose.
Dividing by \(d\) gives (3) since both ratios of coordinates are at most \(e^{o(n)}\).

Let \(A_n\) denote the entire event counted in (2).
For each \(i\in V_*\) the members of \(A_n\) regular at \(i\) in one star fiber meet all three center lower tests of F0437.
Homogenizing the constant terms with \(x_0\) preserves all corners, and the affine disk rescaling preserves the supremum tests.
Changing a star changes only the indicated row and column of \(Y\), by norms at most \(\sqrt n\,n^{C_0}\) each.
The common \(L\) and the uniform rates allow the two labels in every such fiber, since a sequence of failing fibers would contradict F0437 along that sequence.
Members irregular at \(i\) have label zero there.

If \(\mathbb P(A_n)\ge n^{-B}\) along a subsequence, the exceptional mass in F0438 at \(B+1\) is strictly smaller, even with labels defined using \(A_n\).
There is no product-law assertion after restriction.
The certificate works for every source set, so it suffices to select the sources afterwards from at least \(sn-\rho n-1\) usable sites in \(V_*\).
Each alternative at such a source retains the reference label in the same fiber.
Only the reference must be usable there.

### Analytic tests for the same reference

Both comparisons use exactly the reference columns.
For a row change \(u_{\rm row}\) the expression in F0437 (3) is \((P_h)_i\wedge\sum_t (u_{\rm row})_t(P_h)_t\), including across zeros of \(d\) by the adjugate formulas.
Subtracting the two expressions cancels the reference increment and leaves the signed difference of the alternatives.
Division by \(d_{il}\) costs at most \(n^{C_0}\), giving (5) with at most \(12+12\) exceptional indices independent of \(z\).
This also gives the plus sign in (5), since F0430 defines the offset with a minus sign.

The mean log deficit of \(d\) on \(D'=D_{1/4}\) is \(o(n)\) by its center test and F0437 (4).
One sublinear threshold therefore gives a common set \(\Omega\) of relative area \(1-o(1)\) with reciprocal bound \(e^{o(n)}\).
The identity \(YJ=dI\) gives (4), with exterior part \(-dc_h\) for \(Mp_h\).
The combined forcing set \(\{j\}\cup J_h\) lies in \(V_0\) and has size at most \(r_*\).
Taking \(q=-c_h\) in F0439 gives
\[
                 s_{\min}((P_h)_{O,:})\ge |d| n^{-C_0-4}.
\]
One may take \(K=e^{o(n)}\) dominating the norms and reciprocal least singular values for all \(h\) on \(\Omega\).
The weaker basis hypothesis of F0439 then holds with any fixed positive polynomial exponent.
Both basis norms are subexponential, and the polynomial row bound and constant directional thresholds are independent of \(K\).

The measurable norm cuts on \(V_*\) lose at most \(2\kappa n\) rows, giving \(|G_z|\ge n-\rho n-1-2\kappa n\ge(1-\varepsilon)n\) eventually.
Testing a wedge against a unit \(w\) amounts to multiplying by the unit column \((w_2,-w_1)^{\mathsf T}\).
Thus at most \(\kappa n\) directional failures remain for each \(w\).
The change of basis multiplies wedge moduli by at most \(e^{o(n)}\), so the bound in (5) beats \(e^{-10\alpha n}\).
F0438 now supplies one \(h\) for all cuts and a fixed list per admissible edge on at least \(0.995\) of \(\Omega\).
The signed positions are distinct, so the coefficients are bounded by \(n^{2C_0}\).

### Compression with restricted sources

The relative area limit gives a point in \(\Omega\cap D'_{1/16}\).
Since \(\kappa<u/1000\), the two norm losses and the directional loss within \(S\) fit the respective \(0.1|S|\) and \(0.01|S|\) allowances for large \(n\).
The projection grid selection with \(|S|\) rows therefore gives two separated sets of size at least \(|S|/5\).
For each set separately, \(\eta n\) or more deficient targets would receive fewer than \(n\cdot n^{1-\chi}\) pairs, contradicting the cut lower bound.
With at least \(\eta n\) nondeficient targets left, averaging their \(n^{2-2\chi}\) or more incoming anchor pairs over at most \(n^2\) choices gives a group of size at least \(\eta n^{1-2\chi}\).
These are the only uses of the cut condition in F0431.

Each edge separately has its required estimate on more than \(0.98\) of \(D'\) eventually.
Removing the determinant of the basis costs at most \(e^{2\xi n}\), and the numerator estimate on \(D'_{1/2}\) follows with exponent \(\alpha/5\).
Within each group a vector perpendicular to the fixed coefficient columns annihilates both lists of offsets.
The anchor determinant is at least \(e^{-3\xi n}\) at the selected point, so division after projection gives component exponent \(\alpha/6-45\xi>\alpha/10\) without a common pointwise lower bound.
This margin absorbs the polynomial sum over groups.
The unused axes cost at most \((\rho+3\eta)n+1\le\eta_{k_0}n\), and the coefficient spans cost at most \(2\eta^{-1}n^{3/50}\le n^{1/10}\).
Both are fixed throughout \(D'_{1/4}=D_{1/16}\).

The fraction of this last disk outside \(\Omega\) is at most 16 times the discarded fraction in \(D'\).
On the rest, division by \(\|p_0\|\ge |d|\) gives residual plus distance at most
\[
                 e^{o(n)}(e^{-an}+e^{-\alpha n/10})\le e^{-n/k_0}.
\]
This contradicts the half-area exclusion with the same \(E,V\), even though the unit vector varies with \(z\).

### Sources and scope

I found no missing substantive source for the new deductions.
I checked the project inputs at the interfaces below and compared the independent findings on the unchanged estimates after my initial inspection.
The disk and response conclusions are hypotheses here.
I did not re-audit their probabilistic derivations, the underlying graph lemmas or any external source, or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Exterior probability](../../claims/Yin_C_F0445_v1.md#statement) | Full quantifiers, uniform hypotheses, center inverse, usability and strict bound (2). |
| [Finding](#finding) | [Cofactors and labels](../../claims/Yin_C_F0445_v1.md#proof) | Entire argument starting with parameter order, ratios, star fibers and exterior mass. |
| [Finding](#finding) | [Column tests](../../claims/Yin_C_F0445_v1.md#wedges) | Both comparisons, signed lists, exceptions, common area, normalization and single test. |
| [Finding](#finding) | [Fixed subspace](../../claims/Yin_C_F0445_v1.md#capture) | Restricted cuts, analytic estimates, dimensions, area and contradiction. |
| [Finding](#finding) | [Disk test](../../claims/Yin_C_F0444_v1.md#statement) | Hypotheses (1), (2) and exclusion (4), including the scalar bound and radii. |
| [Finding](#finding) | [Row classes](../../claims/Yin_C_F0437_v1.md#statement) | Family assumptions, ordered comparisons, usability and uniform exceptions. |
| [Finding](#finding) | [Forced responses](../../claims/Yin_C_F0439_v1.md#response) | Central response with one forcing vector and restriction to O. |
| [Finding](#finding) | [Basis](../../claims/Yin_C_F0439_v1.md#basis) | Support, weaker lower bound, Borel choice and bounds independent of K. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Application scope only. |
| [Finding](#finding) | [Simultaneous changes](../../claims/Yin_C_F0438_v1.md#statement) | Graph, labels, exceptional mass, source choice, losses and all cuts for one test. |
| [Finding](#finding) | [Mark and move conventions](../../claims/Yin_C_F0430_v1.md#statement) | Unordered marks, directed weights, signed positions and offsets. |
| [Finding](#finding) | [Log modulus](../../claims/Yin_C_F0437_v1.md#calculus) | Mean deficit and relative area for the minor determinant. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0431_v1.md#statement) | Constants, radii and matrix hypotheses with restricted sources. |
| [Finding](#finding) | [Row sets](../../claims/Yin_C_F0431_v1.md#panels) | Projection grid selection within the sources. |
| [Finding](#finding) | [Pair covering](../../claims/Yin_C_F0431_v1.md#proof) | Edgewise numerator bound and sufficiency of two source sets. |
| [Finding](#finding) | [Division](../../claims/Yin_C_F0431_v1.md#division) | Fixed spans, determinant deficit and uniform projected error. |
| [Finding](#finding) | [Row review](Yin_R_F0441_v1.md#finding) | Unchanged row-class and area estimates. |
| [Finding](#finding) | [Graph review](Yin_R_F0442_v1.md#finding) | Unchanged certificate and conditional validation scope. |
| [Finding](#finding) | [Compression review](Yin_R_F0435_v1.md#finding) | Unchanged analytic and panel estimates. |
| [Finding](#finding) | [Response review](Yin_R_F0443_v1.md#finding) | Scope of the assumed normalization and response conclusions. |
| [Finding](#finding) | [Disk review](Yin_R_F0448_v1.md#finding) | Scope of the assumed cofactor bounds and exclusion. |
