---
author: Yin
---

# A fixed primitive for mixed differences with moving rank errors

## Finding

At 2026-12-27T10:26 UTC I independently reviewed for Yin the full [C2065 v1 proposal](../../claims/Yin_C_A2065_v1.md#decision-initial) dated 2026-12-27T10:22 UTC.
As an isolated reviewing agent I had no role in proof development and received no development discussion, author defense or prior verdict on C2065.
I first checked the statement, argument, relevant Task contracts and the mathematics of C2064, then checked the selected decisions and the coverage of the review of C2064.
I find (2) and (3) correct for the original sequence with the order of limits in (1).
The same primitive works at every positive height and may be bounded when \(\rho>0\).
The conclusion concerns a fixed list of abelian cosets and does not decide the determinant questions of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) or the finite-rank criterion of [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract).

### Zero error and the choice of a candidate

Write \(F_n=\Delta f_n\), \(N=2^m\) and \(d(Y)=\int\min(1,|Y|)\).
The inequalities \(D_1(Y)\le d(Y)\le\sqrt{D_1(Y)}\) and [C2064 (1)](../../claims/Yin_C_A2064_v1.md#statement) give the quotient Cauchy property when \(\rho=0\).
The subspace \(S\) is closed and the adjusted successive differences along a subsequence can have summable \(d\).
Their clipped moduli then have finite sum almost everywhere, so the series converges absolutely there and converges in probability.
Adding the initial term yields a representative \(g\) of the quotient limit, which applies to the whole Cauchy sequence.
Each vertex has Haar marginal and all coefficients have modulus one, so \(\Delta\) is continuous in probability.
The \(j\)-th factor kills \(e_{h_j}L^0(X/U_j)\) since \(w_j(h_j)e_{h_j}(z-w_j)=e_{h_j}(z)\) and \(z-w_j,z\) have the same quotient image.
This gives (2) at every fixed height without any integrability assumption.

For positive \(\rho\), the vectors of weighted indicators have squared norms bounded by \(\sum_l4^{-l}\).
The diagonal coordinate limits belong to the closed span by the same bound on finite sums of squared coordinates, and approximation by finite sums gives weak convergence there.
After thinning and centering, the squared norm of an average of length \(L\) is at most
\[
  \frac{C}{L}+\frac{2}{L^2}\sum_{j=1}^L(j-1)2^{-j}.
\]
Choosing lengths with summable bounds gives simultaneous convergence almost everywhere in every listed coordinate by integration.
All frequencies below refer to these lengths.

For each dyadic \(r\), a rational center within \(r/2\) of \(F_k(\omega)\) gives a listed ball covering its \(r/2\)-neighborhood.
Every term outside that ball contributes one to the clipped comparison at \(r/2\).
Fatou's lemma and the vanishing fraction of indices \(n_j<k\) give
\[
 \int (1-c_r)\le\sup_{a,b\ge k} D_{r/2}(F_a-F_b).
\]
First send \(k\) to infinity, then use monotonicity of \(c_r\) in \(r\) to obtain (4).
No tightness of a putative limiting distribution is needed.
On \(c>1/2\) the first qualifying balls exist, intersect pairwise by addition of frequencies, and have centers at mutual distances at most the sum of their radii.
Their measurable limit \(F\) has lower frequency at least \(c\) in every neighborhood.
Disjoint neighborhoods exclude two such majority values.
The complementary definition gives \(b\le2(1-c)\) everywhere.
At height \(t\), a neighborhood of radius \(\epsilon t\) bounds the pointwise upper limit of the averaged cost by \(b+\epsilon^2\).
Letting \(\epsilon\downarrow0\) and applying Fatou to the complements proves (5).

### Subdivision and extension

The cut at \(M\) is possible since \(F\) is finite almost everywhere and \(\rho>0\).
The integrand defining \(B\) has total integral at most \(3\rho\), giving \(\mu(B)\le6N\rho/\gamma\).
In the [enlargement](../../claims/Yin_C_A2064_v1.md#enlarging-the-exceptional-set), addition of Haar increments gives \(M_I M_J=M_{I\cup J}\).
For almost every \(z\in A\), a vertex with \(I\subseteq J\) stays outside \(B_J\) by invariance.
Otherwise its conditional probability of hitting \(B_J\) is at most \(\eta^{|I\cup J|-|J|}\le\eta\).
The union over pairs costs at most \(N^2\eta=1/(8N^2)\).
Summing the bounds for the individual \(B_J\) gives the first estimate in (6).
These arguments count multiplicities and allow coincident or trivial directions.

In [subdivision](../../claims/Yin_C_A2064_v1.md#subdivision-at-the-surviving-vertices), \(T_{j,w_j}T_{j,v_j-w_j}=T_{j,v_j}\) gives the sign and phase \(q_I\) in (7).
For fixed \((w,z)\) every \(v^I\) separately has product Haar law.
Unconditionally each \((v^I,z_I)\) has the original cube law, so Fubini permits all the required full-measure conditions at once.
On almost every good cube the conditional expected sum of the \(N\) errors and tail indicators is at most \(\gamma/2\).
A choice with total below \(\gamma<1\) excludes every tail indicator.
For any accuracy \(\delta>0\), simultaneous accuracy \(\delta/N\) in the \(N\) terms has lower frequency at least \(1-\gamma\) by a union bound.
At each dyadic radius a listed ball containing a neighborhood of the sum therefore has frequency at least \(1-\gamma\).
This gives \(c(w,z)\ge1-\gamma\), and uniqueness identifies the sum with \(F(w,z)\), proving (8).
When all \(N+1\) cubes are good the total failure frequency is at most \((N+1)\gamma=1/8\).
An index realizing simultaneous approximation exists at each accuracy, so (7) passes to \(F\) on these triples.

The coefficient at \(z_I\) in \(\Delta\) is \((-1)^m q_I\), explaining the sign in the average for \(h\).
Changing variables separately in each term gives (9).
Conditionally on almost every good cube the probability of some bad subdivision is at most \(1/(8N)\) by (6) at its vertices.
Hence the error is at most \((N+1)/(8N)\) times the essential supremum of \(R\), a factor at most \(1/4\).
The residual inherits (7) from the exact identity for \(\Delta h\).
The primitives sum in \(L^\infty\), where \(\|\Delta\|\le N\), proving \(\Delta g=F\) almost everywhere on the good cubes.
If the set of good cubes is null, one can take every primitive to be zero.

### Return to the full sequence

The bad cubes have measure at most \(N\mu(A^c)\).
For \(n\ge k\), the two-term clipped inequality, averaging and (5) give
\[
 D_t(F_n-\Delta g)\le
  2\sup_{a,b\ge k}D_t(F_a-F_b)+4\rho+2N\mu(A^c).
\]
The finitely many early terms again have vanishing weight.
Taking the tail limit before the supremum in \(t\) gives (2), for example with \(C_m=6+12N^3\eta^{-m}/\gamma\).
Only the bound is uniform in \(t\).
The index at which it is approached may depend on \(t\).

The [selected C2064 decision](../../claims/Yin_C_A2064_v1.md#decision-reviewed-uniform-correction) and [R2031](Yin_R_A2031_v1.md#finding) cover the closedness, cube estimates and common correction at all heights used here.
In particular C2064 (1) on \(f_n-g\) gives one \(s_n\) for each \(n\), with the same clipped cost factor \(K_m\) for every \(t\).
At \(t=1/l\) the residual cost is eventually bounded by \(K_m C_m\rho+1/l\).
Strictly increasing starting indices therefore give \(t_n\downarrow0\) in steps, with the part above \(t_n\) supported on a set of measure at most that cost and the remaining part bounded by \(t_n\).
This proves (3) also for \(\rho=0\).

### Sources

The [approximate rank test in C1931](../../claims/Yin_C_A1931_v1.md#an-approximate-rank-test-in-any-inclusion) concerns approximation of a fixed element by one tracial subalgebra and serves only as a comparison.
Its separate argument for combining scales enters through C2064.
For attribution of the Hilbert space averaging step I checked the definition and the uniformly convex case in the opening paragraph of [Encyclopedia of Mathematics, Banach–Saks property, revision 56817](https://encyclopediaofmath.org/w/index.php?title=Banach-Saks_property&oldid=56817).
The direct sum is a Hilbert space and hence uniformly convex by the parallelogram identity.
The arithmetic means are justified locally by the squared norm calculation above.
I used this reference only to identify the property and did not review the original papers.
I found no unresolved mathematical input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2065 v1 proposal](../../claims/Yin_C_A2065_v1.md#decision-initial) | Fixed proposal dated 2026-12-27T10:22 UTC and roles of the selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2065_v1.md#statement) | Fixed list, arbitrary measurable functions, (1)–(3), both error regimes, dependence of constants and bounded choice for positive error. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2065_v1.md#argument) | Whole proof including the quotient, common frequencies, (4)–(9), null sets, geometric extension, original sequence and diagonal selection. |
| [Finding](#finding) | [C2064 v1 decision](../../claims/Yin_C_A2064_v1.md#decision-reviewed-uniform-correction) | Direct dependency for the mixed character setup, closedness, clipped correction (1), enlargement (5)–(6) at smaller threshold and subdivision. |
| [Finding](#finding) | [R2031](Yin_R_A2031_v1.md#finding) | Coverage of those unchanged inputs, including the scale argument for one correction. |
| [Finding](#finding) | [C1931 v1 rank test](../../claims/Yin_C_A1931_v1.md#an-approximate-rank-test-in-any-inclusion) | Comparison only with approximation by one subalgebra. |
