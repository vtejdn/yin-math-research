---
author: Yin
---

# Independent review of common matrix values under an approximate transpose relation

## Finding

On 2026-12-26T09:39 UTC an isolated agent for Yin reviewed the complete statement and argument of [Yin_C_F0580_v1](../../claims/Yin_C_F0580_v1.md#statement) at its [candidate decision](../../claims/Yin_C_F0580_v1.md#decision-regularized-candidate).
The reviewer took no part in development and used the fixed candidate, the mathematical inputs below and the applicable rules without prior review findings or development discussion.

**Verdict.** The deterministic tests, source criterion and cofactor application pass at the stated precision for the deletion model in which the auxiliary changes use only the common active slots.
The vanishing of the other positive columns in the application uses this hypothesis from the preceding example.
I found no remaining proof gap at this scope.
The site estimate is assumed and the exceptional sites in (6) may depend on \(P\).
The result supplies neither a common good set for all \(P\) nor an almost-sure convergence assertion for Axis A.

### The regularized difference

Put \(c=r^2\) and \(k=|I|\).
Restriction to an orthonormal basis of the prescribed subspace preserves the simultaneous approximation because each requested row extends by zero on its orthogonal complement.
Rescaling to coefficient norm one costs at most a fixed dimension factor.
Compression costs at most \(e^{-\xi n}\epsilon\) times the norm of the realizing functional.

The coefficient of \(z^c\) in the mixed minor with the ideal increment has modulus \(\Lambda\).
For \(v\ge1\) increments in the difference rows, expansion along the remaining \(k-v\) original difference rows bounds each contribution \(H\) by
\[
  |H|\lesssim \epsilon^{c-k}(e^{-\xi n}\epsilon)^v
            \Lambda\epsilon^{-(c-k+v)}
   =e^{-v\xi n}\Lambda .
\]
With no difference increment all lower rows are increments, and their error costs \(\lesssim e^{-\xi n}\epsilon\Lambda\).
This also covers \(k=0\) with the empty minor and \(k=c\) with no regularizing columns in the chosen minor.
Evaluation of this coefficient along the line costs only a subexponential factor, so \(\|Q\|_c\gtrsim\Lambda\).

The regularized rows have full rank for every \(\epsilon>0\), and their squared volume is the sum of squares of the weighted minor moduli.
At a passing site the joint minor therefore bounds the volume of the last rows on the kernel from below by \(e^{-o(n)}\), by orthogonal projection.
Their upper norm bound gives the same type of lower bound on their least row stretch.
Write \(Y_0,Z_0\) for the two components of a bounded right inverse on this kernel.
Then \(F_iY_0=I+E\) with \(\|E\|\lesssim e^{-\xi n}\epsilon\), while \((G_i-F_i)Y_0=-\epsilon Z_0+O(e^{-\xi n+o(n)}\epsilon)\).
Using \(Y_0(I+E)^{-1}\) proves (3) for every target at that site.
One polynomial suffices per common subspace, so a fixed list costs the sum of the exceptional fractions.

### Transfer to the actual observations

The top blocks differ by \(\lesssim e^{-\xi n}\epsilon\) in operator norm, including the products with \(A\) and passage to Boolean coefficients.
The shear in (7) fixes \(P_0=(P,0)\), whence
\[
 (L-L')\wedge P_0
   =\left(\bigwedge\nolimits^{s+1}B_w-I\right)(L'\wedge P_0).
\]
Its norm is \(\lesssim e^{-\xi n}\Gamma'_P\) by the fixed exterior degree and interpolation on each radial line.
The same calculation in degree \(s\) compares the suprema \(\Gamma,\Gamma'\) within \(1+o(1)\), since every restricted row extends with the same norm.
In particular the relative error stays small even for arbitrarily small \(\epsilon\).

At a maximizer \(w_*\) of \(\|L'\|\), write the orthogonal projection of \(P_0\) onto the regularized range as \(\widehat T'(w_*)c=P_0-e\).
The distance formula gives \(\epsilon\|c\|\le\|e\|\le\delta\).
Differentiating \(L'\wedge\widehat T'c=0\) with \(c\) fixed gives
\[
 L'(w_*)\wedge(T'(w)c,0)=-DL'(w_*)[w]\wedge(P_0-e).
\]
The two terms on the right have norms at most \(O(\Gamma'_P)\) and \(O(\delta\Gamma')\) for unit directions by the polynomial derivative bound.
Division by \(\Gamma'\) gives the claimed distance estimate.
When \(\delta<1/2\), (4) and equivalence of the corner and coefficient norms give \(1\lesssim\beta+\eta\delta/\epsilon\).

If \(\beta>0\), evaluation on supports of size at most \(D\) detects a scalar active component of size \(\gtrsim\beta\).
The alternating difference on each of \(s+1\) fresh disjoint sets of \(D+1\) axes supplies a nonempty string retaining this bound.
Multiplying by one coordinate from each string gives a diagonal evaluation matrix with minimum stretch \(\gtrsim\beta\).
Each product is approximated with error \(\lesssim e^{-\xi n}\epsilon\|c\|\lesssim e^{-\xi n}\delta\) using only a positive active coefficient.
A unit combination orthogonal to the range of dimension \(s\) thus gives \(\beta\lesssim\delta\).
This holds trivially for \(\beta=0\), and the ratio bound follows, including \(\eta=0\).
For \(\delta\ge1/2\) the ratio is immediate.

The two positive tags admit a right inverse of subexponential cost by inversion of their approximate identity matrix.
In the resulting coordinates the padded summands have disjoint intervals of first-tag powers, preserving a coefficient norm \(\gtrsim\Gamma'_P\).
Changing the tags costs \(\lesssim e^{-\xi n}\epsilon\) each and the exterior coordinates change by \(\lesssim e^{-\xi n}\Gamma'_P\) in this pairing.
The total error is negligible compared with \(e^{-(\log n)^3-o(n)}\Gamma'_P\).
This proves (6) on the original rows.
For (5), wedging kills \(\widehat T c\), leaving only \((e,-\epsilon c)\) in the second estimate, and the first follows by testing arbitrary unit columns.

### Sources and inactive slots

The inverse of the combined coefficient matrix between its retained singular subspaces costs at most \(e^{2\xi n}/\epsilon\).
Thus the joint operator error \(e^{-4\xi n}\epsilon\) gives off-source residual at most \(e^{-2\xi n}\).
When the output space is admissible, a correcting map prescribed on \(Z\) extends by zero on its orthogonal complement.
All other hypotheses of the site theorem remain necessary for that invocation.
Projection onto \(\mathcal E^\perp\) has minimum stretch at least \(\sqrt{3}/2\) on \(S_0\).
Inverting there before extracting the disjoint force blocks annihilates the central residual and gives (2) with the available exponential margin.
In the deletion example the two off-central residuals are \(-\Delta c_*\) and \(-\Delta b_*^{\mathsf T}\) in ambient order.
The force comparison aligns them after multiplying the second by \(\sigma\).
Passing to \(M_0\) adds only the projected transpose error because both correction ranges lie in \(\mathcal E\).
The \(e^{-5\xi n}\epsilon\) margin absorbs the list norms and allowed common rescaling.

For the Boolean derivative take \(h=R^2,\ d=2a_0,\ k=0,\ l=(p_1+1)R^2+8rR\) in the derivative estimate.
The alternative supplies its square-free quadratic part and the \((p_1+1)R^2\) linear coefficient forms.
Together with the at most \((2a_0-1)R^2\) excluded forms this gives the claimed count.
The eight linear response lists are common to all corners.
Using the unreduced difference in these forms preserves weighted degree at most \(2a_0\), so the further deletion works for every \(P_x\) at once.

In the notation of the change calculation let \(W=e_l e_j^{\mathsf T}\) be the \(r\)-by-\(R\) unit with \(j\le r\).
The active-only changes give zero inactive columns of \(F_{t'}^+\) and \((G_{t'}^+)^{\mathsf T}\) because the corresponding changes of the borders vanish before multiplication by the inverse.
Thus (3) gives \(F_{t'}^+(y)=W\) and \((G_{t'}^+(y))^{\mathsf T}=W+O(e^{o(n)}\epsilon)\) on the full rectangular lists.
Applying (3) alone to arbitrary lists would leave uncontrolled traces from the omitted columns.
The two inverse difference identities apply between the ordered complementary spaces.
Since \(V_s^0=\sigma(u_0Y)^{\mathsf T}+O(e^{o(n)}\epsilon)\) in ambient coordinates, the first and fourth derivative terms under the trace give
\[
  e_l^{\mathsf T} U_s^0 A e_j+e_j^{\mathsf T} A V_s^0 e_l
   = e_l^{\mathsf T}u_0(XA+\sigma YA^{\mathsf T})e_j
      +O(e^{o(n)}\epsilon)
\]
with a further error of the same order from the approximate prescription.
Moving the other two traces to the opposite side gives the coefficient pairs
\[
       \left(-V_{t'}^+(y)e_i,\; -(U_{t'}^+(y))^{\mathsf T}e_i\right),
       \qquad 1\le i\le r .
\]
They are independent of \(x\) and of subexponential norm.
The same representation scales by the product of the two common scalars, even if these are small.
Retaining the force lower bounds under a change of scale uses the stated reciprocal bound.

For distinct active unpivoted indices the two corresponding entries separately bound the scalar multipliers of the normalized factors.
For coincident indices, \(b=\|\pi_{\rm act}(\lambda h+\mu h')\|\) dominates \(|\lambda+\mu|\) and hence controls \(|\mu|\|\pi_{\rm act}(h-h')\|\) up to the factor bounds.
The assumed lift estimate adds at most \(\lesssim\eta|\mu|\), which gives (4).

**Sources and choices.** The cited local arguments supply the required interfaces, with no unresolved external proof input at this conditional scope.
Finite tie rules, orthogonal projections, singular subspaces with the specified cutoff and least-norm inverses give Borel choices.
Continuous maxima on a fixed compact ball can be selected by nested closed subdivisions retaining the maximum, and the same method selects lifts of minimum norm under the closed approximation constraints on the first feasible integer ball.
The probabilistic proof of the site theorem and any simultaneous application over spectral parameters are outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0580_v1.md#statement) | Both deterministic tests, all precision and exceptional-set quantifiers, source and cofactor consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0580_v1.md#argument) | Whole argument starting with the regularized minor, including the inverse on actual rows. |
| [Finding](#finding) | [Relative stability](../../claims/Yin_C_F0580_v1.md#relative) | Every paired direction, derivative estimate, tag separation and transfer to the original rows. |
| [Finding](#finding) | [Forces](../../claims/Yin_C_F0580_v1.md#forces) | Combined operator cutoff, simultaneous lifting and signed deletion example. |
| [Finding](#finding) | [Application](../../claims/Yin_C_F0580_v1.md#application) | Rectangular change with unused auxiliary columns, trace errors, scaling and both pivot cases. |
| [Finding](#finding) | [Common observation](../../claims/Yin_C_F0576_v1.md#statement) | Dimensions, coefficient conventions and regularized operators. |
| [Finding](#finding) | [Exterior derivative](../../claims/Yin_C_F0576_v1.md#volume) | Projection, differentiated identity and disjoint Boolean evaluations. |
| [Finding](#finding) | [Tagged row](../../claims/Yin_C_F0576_v1.md#row) | Homogeneity, coefficient separation and upper bounds. |
| [Finding](#finding) | [Change](../../claims/Yin_C_F0576_v1.md#change) | Trace convention, ordered products and two bounded coefficient lists. |
| [Finding](#finding) | [Cofactors](../../claims/Yin_C_F0576_v1.md#columns) | Rank-one formula, normalization and active-coordinate comparison. |
| [Finding](#finding) | [Boolean derivative](../../claims/Yin_C_F0570_v1.md#statement) | Weighted degree, deletion dependence and uniformity over the polynomials. |
| [Finding](#finding) | [Response](../../claims/Yin_C_F0570_v1.md#response) | Alternative-dependent restrictions, common deletion and both orders of the resolvent identity. |
| [Finding](#finding) | [Site test](../../claims/Yin_C_F0539_v1.md#statement) | Assumed homogeneous bounds, residual threshold and varying exceptional sets. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the motivating planar problem only. |
