---
author: Yin
---

# The affine Brown law in probability for independent Hermitian arrays

<a id="finding"></a>
## Independent finding

At 2026-12-15T14:26 UTC an isolated Codex reviewer for Yin checked the complete [F0403 v1 candidate](../../claims/Yin_C_F0403_v1.md#statement) dated 2026-12-15T14:23.
The reviewer took no part in proof development and formed initial findings from the candidate, the Task, the applicable rules and the necessary mathematical inputs without prior verdicts, proposer discussion or author defenses.
Only then did the reviewer consult the independent findings on the input claims listed below.

The proof establishes weak Brown convergence in probability, mean weak convergence and (2) for every fixed scalar affine form under the stated sufficiency hypotheses.
It proves the converse with separate diagonal controls and the expectation upgrades under the average raw moment bound.
These results address the affine case of [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) and the corresponding modes in [Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes).
The argument leaves almost-sure convergence under arbitrary couplings and sufficiency for general products open.
This finding does not assess completion of F0012.

### From the singular vectors to the row tests

In the collinear case the strip in the rotated disk has area at most \(4R e^{-an}\).
In the other case, conditioning on the array leaves only finitely many roots of the principal characteristic polynomials, so all inverses exist almost surely.
F0401 (2) gives \(\log^-s_2=o_{\mathbb P}(n)\).
Using F0401 (3) at fixed residual exponent \(a\) and successively smaller coordinate and fraction tolerances for \(M\) and \(M^{\mathsf T}\) gives (4) by deterministic diagonal selection.
With \(w\) conjugate to the least left singular vector, \(M^{\mathsf T}w=s_1\bar y\).
On regular pairs the leading term of \(G_{ij}\) has modulus at least \(s_1^{-1}e^{-o(n)}\), hence relative error at most \(e^{-an+o(n)}\).
This proves the ratio estimates, including their absolute errors, and gives \(|1/G_{ii}|\le e^{-an+o(n)}\).

All row variables over the active colors are independent of the principal data, level and pivot diagonal.
Block inversion gives \(G_{I,i}/G_{ii}=-H^{(i)}M_{I,i}\) and \(G_{i,I}/G_{ii}=-M_{i,I}H^{(i)}\).
The two increments are \(c_\alpha d,c_\alpha\bar d\), giving the coefficient \(-c_\alpha^2\) of \(|d|^2 H^{(i)}_{jj}\) in (5) and both terms of (6).
Conjugating a lower entry preserves the absolute tail bound.
Slow truncation for finitely many colors followed by two square-root thresholds gives common vanishing bounds on the normalized tail, fraction of exceptional coordinates and fraction of exceptional rows.

F0402 applies with exponents \(a/2>a/3\) and at most \(dn\) coordinates for \(d\) colors.
The expected fraction of rows with a small polynomial value and failed conclusions is \(o(1)\) before imposing any singular-vector event.
Markov therefore loses only \(o(n)\) rows outside a set of vanishing probability.
Each surviving regular row has a small value, so F0402 (4) controls the actual fixed-sample loss in every color except on \(o(n)\) sites.
For each direction in F0402 (3), at most \(\sqrt{\epsilon_n}n\) good coordinates have excluded direction mass above \(\sqrt{\epsilon_n}\).
This works in a fixed color after dropping the initial exceptions.
Intersecting both orientations costs only \(o(n^2)\) ordered pairs.
No step conditions the failure probability on a rare small value.

### Deleted inverses

When the squared directions have diameter at most \(\epsilon\), the two chosen unit directions differ up to sign by \(O(\epsilon)\) since the product of their sum and difference has modulus at most \(\epsilon\).
After division by \(c_\alpha d_\alpha\) the coefficient of \(G_{ij}/G_{ii}\) is the conjugate squared direction.
The real smallest singular value of \((p,q)\mapsto c_1p-c_2q\) is positive, so the difference of the two coefficients of \(H^{(i)}_{jj}\) has modulus at least \(c/n\).
Thus the bound on that entry is \(O(n^2u+n\epsilon e^{o(n)})\).
The reverse case costs only the diagonal ratio by the two-by-two minor formula.

For larger diameters on both orientations, the two selected directions on one orientation exclude \(o(1)\) mass each under the same law at each of \(n-o(n)\) third sites.
Using one common direction there and subtracting the divided equations gives the bound \(2Cu/\epsilon\).
The reverse orientation can use its own direction and the same third site.
The left side of (8) expands to \(G_{jk}(1-G_{ji}G_{ij}/(G_{ii}G_{jj}))\), proving the identity.
Since \(u/\epsilon=e^{-an/4}\), all ratio losses still give (7).

### From conditional changes to a deterministic phase

Dividing (5) by \(c_\alpha y_j/y_i\) costs \(e^{o(n)}\), giving (9) for every permitted change.
One change of modulus at least \(1/n\) forces \(\big||t|-1\big|\le e^{-an/12+o(n)}\) for \(t=T_j/T_i\).
Thus the excluded contribution to \(n\mathbb E'|d+t\bar d|^2\) is bounded by \((1+|t|)^2o(1)\), and the permitted contribution is exponentially small.
Subtracting the conditional mean removes the realized entry exactly.
The remaining second moment multiplied by \(n\) is \(1+|t|^2+2\Re(\bar t\rho)\).
As \(|\rho|\le1\), (10) forces \(t=-\rho+o(1)\) with the indicated orientation.

Normalizing the reference ratio to unit modulus changes it by \(o(1)\).
For each color the corresponding matrix entry before summing is \(P_i(W_{\alpha,ij}+(P_j/P_i)\overline{W_{\alpha,ij}})\).
Its unconditional second moment is \(o(1/n)\) on the reference pairs and at most \(4/n\) elsewhere.
Cauchy–Schwarz over the fixed coefficients proves (11) under the original law.
For any other retained realization the intersection with the reference pairs still omits only \(o(n^2)\) pairs.
A regular row with \(o(n)\) omissions gives
\[
 \frac{w_j}{\lambda}-P_jy_j
   =P_i y_j\left(\frac{T_j}{T_i}-\frac{P_j}{P_i}\right)
\]
on that row's common pairs.
The relative error and exceptional count have deterministic vanishing bounds in the required normalizations.
The residual sum is at most \(e^{-an}(1+|\lambda|^{-1})\le e^{-an/2}\).
F0401 (5) applies at exponent \(a/2\) without a norm restriction on \(w/\lambda\).
Its proof restricts to the subsequence since the variance sums, probability bounds and path estimates are needed only there.
The phase is fixed before this application, so the retained event of probability bounded below contradicts the exclusion.

### Planar and mean limits

Equation (3) controls \(n^{-1}\log^-s_1\) for each tolerance in joint probability.
F0401 supplies the sum from \(2\) through \(h\).
For normalized disk area, denote the full bottom sum divided by \(n\) by \(B\) and the area fraction where \(B>\eta\) by \(p\).
Then \(\mathbb E p\to0\) and \(\int B\le\eta+\sqrt p\,\|B\|_2\).
On a further subsequence with (1) almost sure, F0398 bounds the norm by a tight random variable using all negative logs.
This proves the integrated limit in probability, and another diagonal extraction gives almost-sure integrated limits on all integer disks.
F0398 applies on these paths, as its summable bounds restrict to the chosen sizes and its weak singular comparison uses the combined diagonal only after removing the individual diagonals.
The subsequence criterion yields both claimed probability limits on the full sequence.

Integrals of bounded continuous tests then converge in mean absolute error.
The separate diagonal assumptions imply (1) by \(1+\sum_j u_j\le\prod_j(1+u_j)\) for \(u_j\ge0\), and permit the length-one mean converse of F0397 without assuming (L-off) in that direction.
For an affine map \(y\mapsto b+cy\) with \(c\ne0\), both potentials acquire the same constant \(\log|c|\) and the argument \((z-b)/c\).
The transformed disk is bounded and the area factor is \(|c|^2\).
Constant forms have identical measures and potentials almost everywhere.

The raw moment bound makes the expected average absolute normalized diagonal \(O(n^{-1/2})\) in each active color by Cauchy–Schwarz.
The degree-one tail estimates of F0393 hold before any weak convergence hypothesis, so bounded cutoffs and their vanishing mean second-power tails suffice through growth exponent two.
For every integer \(m\ge1\) the centered kernel bound and Jensen control the \(m\)-th moment of the norm error by a constant times \(1+\mathbb E\int |y|^2\,d\mu_n(y)\), uniformly bounded.
Choosing \(m\) strictly larger than the requested power gives uniform integrability.

### Source scope

I checked the unchanged input interfaces against the independent reviews of [approximate kernels](Yin_R_F0405_v1.md#finding), [row differences](Yin_R_F0406_v1.md#finding), [planar integration](Yin_R_F0402_v1.md#finding), [the converse and affine pushforward](Yin_R_F0401_v1.md#finding) and [tails and kernels](Yin_R_F0397_v1.md#power-tests).
I found no outstanding source issue for these uses.
I relied on their recorded source checks and did not repeat the original external proof audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0403_v1.md#statement) | Fixed affine forms, combined and separate diagonal hypotheses, probability, mean and moment conclusions. |
| [Finding](#finding) | [Proof](../../claims/Yin_C_F0403_v1.md#proof) | Entire proof through the limit and converse, including the collinear case, singular decomposition and uniform tolerances. |
| [Finding](#finding) | [Row changes](../../claims/Yin_C_F0403_v1.md#row) | Independence, both orientations, mixed changes and simultaneous exceptional bounds. |
| [Finding](#finding) | [Minor comparison](../../claims/Yin_C_F0403_v1.md#diagonal) | Both diameter cases, common third site, determinant identity and (7)–(8). |
| [Finding](#finding) | [Phase](../../claims/Yin_C_F0403_v1.md#phase) | Conditional losses, pseudovariances, deterministic reference and paired exclusion. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_F0403_v1.md#limits) | Integrated residual, probability limits, necessity, affine transformations and expectation upgrades. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization and averaged (L-off) in each active color. |
| [Finding](#finding) | [Other singular values](../../claims/Yin_C_F0401_v1.md#statement) | Joint probability for indices two through the logarithmic cutoff and both coordinate exclusions. |
| [Finding](#finding) | [Paired kernels](../../claims/Yin_C_F0401_v1.md#paired) | Deterministic diagonal unitary, relative allowance and residuals along the tested sizes. |
| [Finding](#finding) | [Quadratic row](../../claims/Yin_C_F0402_v1.md#statement) | Uniform small-value intersection bound, weighted directions and realized single-coordinate changes. |
| [Finding](#finding) | [Square integral](../../claims/Yin_C_F0398_v1.md#integral) | Whole-space negative log bound and weak singular comparison on extracted paths. |
| [Finding](#finding) | [Residual criterion](../../claims/Yin_C_F0398_v1.md#statement) | Almost-sure combined diagonal condition and integrated bottom criterion on a further subsequence. |
| [Finding](#finding) | [Converse](../../claims/Yin_C_F0397_v1.md#statement) | Length one, mean laws and individual active diagonal controls. |
| [Finding](#finding) | [Mean tails](../../claims/Yin_C_F0393_v1.md#mean) | Lindeberg truncation and the bounded average raw diagonal second moment. |
| [Finding](#finding) | [Exterior powers](../../claims/Yin_C_F0393_v1.md#proof) | Degree-one second-power tails in mean for singular values and eigenvalue moduli. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Finite local exponents and arbitrarily high moments of the logarithmic shift. |
