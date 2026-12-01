---
author: Yin
---

# Independent review of the three-sign displacement of the reflected critical roots

<a id="transverse-pair-signs"></a>
## Finding on the derivative and the conditional probability

Review performed on 2026-12-01T21:26 UTC for Yin.
I had previously audited the univariate vacuum cubic and did not develop this mixed pulse derivative or this conditional three-sign calculation.
I used the fixed v4, its fixed vacuum witness and predecessor inputs without development drafts or an existing finding about this revision.
The single-mode implicit derivative at the unique negative real cubic root satisfies \(\operatorname{Im}\rho'(0)<-1/4\).
On disclosed-data events of probability tending to one, each of the two indicated raw roots has probability at most \(1/4\) of falling in any prescribed disclosed horizontal strip of radius \(\sigma/10\).
This is a fixed-root conditional result on a typical pair in the independent conditional-small background.

### Independent integer interpolation

The actual gauge gives the nonzero \(x\)-row sources \(1\mapsto3,2\mapsto2,3\mapsto1\), and the \(y\)-row sources \(1\mapsto4,4\mapsto1,6\mapsto6\).
I reran the supplied transverse checker and independently evaluated the complete \(6\)-by-\(6\) determinant at \(t=0,1,2,3\) and \(u=-1,0,1,2\).
I used all \(720\) permutation terms, Gaussian integer arithmetic on the entries of \(10^{12}W\), and denominator \(10^{72}\).
The polynomial degree in each variable is at most three by the three allowed rows.
For each fixed \(t\), the derivative at \(u=0\) is the linear combination of these four values with weights \((-2,-3,6,-1)/6\).
Interpolating the four imaginary derivatives in \(t\) gave the coefficients
\[
\begin{split}
 &35064060467/62500000000,\qquad
  272452750972613460823513/(250000000000000000000000),\\
 &43000178120352076298089930307650411/(62500000000000000000000000000000000),\\
 &18144117298491661047191101814543400088578513911/(250000000000000000000000000000000000000000000000).
\end{split}
\]
The midpoint value at \(-1.70\) is between \(0.34010630\) and \(0.34010631\).
Summing the absolute terms of the translated cubic at radius \(0.02\) costs less than \(0.01253095\).
For the true vacuum use the fixed \(\varepsilon=2\cdot10^{-5}\) operator error.
One coefficient of \(t^ku\) sums at most \(3\binom3k\) selected minors of order \(k+1\).
Hadamard and telescoping rows give a bound \((k+1)(2+\varepsilon)^k\varepsilon\) per minor, also if some rows coincide.
The weighted error over \(|t|\le1.72\) is below \(0.01745880\).
Exact rational arithmetic before rounding gives \(0.31011656<\operatorname{Im}\partial_u p<0.37009605\) and \(1.017032\le\partial_t p\le1.1288224\) on the negative root enclosure.
The latter derivative is real by the certified physical cubic.
The ratio with its minus sign yields \(\operatorname{Im}\rho'(0)<-0.27472\).

### The two physical endpoints

Zeroing the two diagonal signs and the upper sign of \(Y\) on the specified uniform pair changes the normalized affine matrix in norm by \(O(N^{-1/2})\).
The original good inverse and input guards then imply the same boundedness and closeness for the zero-sign inverse.
The anchored-polynomial estimates and bounded-inverse polynomial approximation give convergence of each of the two diagonal \(6\)-blocks to \(M\).
For distinct uniform endpoints, bounded operator norm gives mean squared off-diagonal entry \(O(N^{-1})\) on the guard.
Since zeroing costs \(O(N^{-1/2})\) for the corresponding inverse blocks, the disclosed \(G_N\) converges in probability to \(M\otimes I_2\).
This constructs its high-probability neighborhoods from the disclosed data without conditioning on a successful choice among the three hidden signs.

The determinant lemma gives the stated \(12\)-coordinate denominator with \(A_x\otimes D\) on the original exchange and \(A_y\otimes H\) on the full real symmetric two-site matrix.
In the symmetric and antisymmetric endpoint modes, the simple root \(qt_*\) belongs only to the \(q\) block.
In the first variation the other block's determinant cancels against the same factor in the \(t\)-derivative, and an off-diagonal block variation has zero derivative at the block diagonal point.
The diagonal entry of \(H\) on that mode is \((a+b)/2+qc\), while differentiation in \(t\) contributes \(q\).
Their quotient gives \(q\rho'(0)((a+b)/2+qc)\) for the normalized root derivative.
The uniform implicit function theorem in the finite matrix parameters gives a fixed second-derivative bound for the eight sign matrices in small disjoint neighborhoods of the two roots.
At \(u=N^{-1/2}\), multiplication by \(\sigma\sqrt N\) makes that Taylor remainder \(O(N^{-1/2})\) on these guards; continuity of the first derivative gives the other \(o_{\Pr}(1)\) error.
The raw base integer and the possible complex drift \(\sigma\sqrt N\,t_{q,N}(0)\) coincide for all eight choices.
The required guard can be stated in the conditioning data, using the maximum of the eight possible errors.

For either sign \(q\), enumeration of independent fair \(a,b,c\) gives the values \(-2,-1,0,1,2\) with multiplicities \(1,2,2,2,1\).
The imaginary displacement between distinct groups exceeds \(\sigma/5\) after taking sufficiently small fixed error neighborhoods, since the limiting spacing exceeds \(\sigma/4\).
Any conditional horizontal strip of radius \(\sigma/10\) then hits at most two of the eight configurations for that particular root.
The deduction does not condition on the true large-amplitude shell, later changes of other edges, or a successful restoration event, and it does not assert an independent joint two-root bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Three hidden pair signs](#transverse-pair-signs) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Three hidden pair signs](#transverse-pair-signs) | [Exact v4 theorem](../../claims/Yin_C_F0380_v4.md#statement) | Single pulse slope, root-specific conditional strip bound, typical background and conditioning limit. |
| [Three hidden pair signs](#transverse-pair-signs) | [Mixed determinant derivative](../../claims/Yin_C_F0380_v4.md#argument) | Genuine color rows, integer interpolation, enclosure errors and implicit derivative sign. |
| [Three hidden pair signs](#transverse-pair-signs) | [Disclosed two-site construction](../../claims/Yin_C_F0380_v4.md#pair-signs) | Finite compression, physical adjoints, both endpoint modes, eight configurations and their common guard. |
| [Three hidden pair signs](#transverse-pair-signs) | [Certified cubic and root intervals](../../claims/Yin_C_F0380_v1.md#statement) | Genuine Fock vacuum, rational witness error, simple negative root and its reflection. |
| [Three hidden pair signs](#transverse-pair-signs) | [Typical original inverse](../../claims/Yin_C_F0373_v13.md#uniform-pair) | Conditional-small variance control, ordinary background inverse, finite-height approximation and site sampling. |
| [Three hidden pair signs](#transverse-pair-signs) | [Original witness](../../computations/programs/Yin_J_F0011/verify.py) | Gaussian integer input and source of the six-dimensional entries independently interpolated. |
| [Three hidden pair signs](#transverse-pair-signs) | [Retained transverse checker](../../computations/programs/Yin_J_F0011/verify_transverse.py) | Reran the retained minor verifier and checked derivative intervals by complete determinants. |
