---
author: Yin
---

# Division modulo the full kernel and decay at an exact pair

## Finding

At 2026-12-27T21:49 UTC I completed an independent mathematical review for Yin of the full statement and argument of [C2146 v1](../../claims/Yin_C_A2146_v1.md#decision-initial), dated 2026-12-27T21:46 UTC.
I worked in a separate agent context and took no part in proof development.
I formed my findings from the fixed mathematics, the relevant Task contracts and the direct mathematical inputs before checking the selected dependency decisions and their review coverage.
I received no development discussion, drafts, author defense or prior verdict on C2146.

The proof establishes (1)–(3), the equivalence with its torsion-free refinement, the ball and image closure assertions and the simultaneous finiteness of the omitted-zero logarithms.
The constants can depend on the fixed matrix and weight.
The comparison leaves the small spectrum of the first limit block to be controlled.
This review makes no completion finding on [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0003](../../tasks/Yin_T_A0003_v3.md#contract) or [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

### Representing rows at all centers

By the triangle inequality the scalar kernel \(e^{t d(x,y)}\|A_{xy}\|_{\rm HS}\) controls multiplication on the weighted vector spaces and its transpose controls right multiplication on rows.
C1162 (5) applies with exponent \(\eta-t>0\).
Summing the latter row bounds at representative output vertices gives continuity in the kernel norm, also for countably many labels.
Adjoints preserve the orbit norm by interchanging endpoints.

The last block makes \(B_s\) onto, of rank \(k\) for the summed trace, and testing on \((v,-e^sAv)\) gives \(W_s=X_sB_s\) with \(|X_s|_t<\infty\) at each finite \(s\).
With \(a\) as in C1162, substitute \(W_s/\sqrt{ka}\), \(U/(\sqrt a|U|_t)\) for nonzero \(U\), and \(\rho/(ka)\) into C1162 (7).
This cancels the factor \(k\) and gives the displayed resolvent bound in C2146.
At each representative the positive square root of the row Gram preserves column norms and every translated Gram form, so the test allows arbitrary output multiplicity.
A scalar test at \(z\) can be transported to its representative, preserving distances and absolute values.
For the adjoint vector \(u\) of this row, Cauchy–Schwarz followed by \(\rho\downarrow0\) gives
\[
             |\langle u,v\rangle|\le\|u\|_{t,z}\|W_sv\|.
\]
The translated adjoint rows of \(B_s\) detect its entire kernel complement.
The representing vectors on \(\overline{\operatorname{im}W_s}\) are unique and hence transform with the prescribed phases.
Summing their squared bounds gives \(b_0(Z_U)\le |U|_t\), and testing \(u=W_s^*v\) gives (5) on its stated domain.

Write \(Z=Z_U\) temporarily.
All products before boundedness of \(Z\) follow entrywise by Cauchy–Schwarz on its rows.
In the first split term the separation of \(E\) from \(f\ne0\) gains \(e^{-tm+2tB_*}\) at \(d(x,z)=m\).
C1162 (10) counts each ordered pair orbit with bounded multiplicity at this radius after summing over representative centers.
For the commutator on \(Q_{0m}\), that counting applies to its weighted entries, while the shell bound costs \(C(1+m)^{p+1}b_p(Z)\) on the other factor.
On \(Q_{1m}\) separation gives \(d(x,z)\le d(x,w)-m+2B_*\) for \(x\in E\) and \(d(w,z)=m\), so the squared sum over centers now applies to the \(Z\) factor.
The commutator costs \(C(1+m)e^{-tm}|W_s|_t\) in operator norm there by \(2t\le\alpha\).
Thus the series converges in the direct sum of Hilbert–Schmidt spaces uniformly in \(R,s\).
Monotone convergence in \(R\) verifies the domain of (5) on each \(fZ^*\delta_{x,j}\) in the sum.

In the second split term the reversed separation gives \(m+d(y,z)\le d(w,y)+2B_*\).
Thus \((1+d(y,z))^p(1+m)^3\le C_p(1+d(w,y))^{p+3}\), and iteration of C1162 (14) from \(b_0(\pi_s)^2=k\) bounds \(b_{p+3}(\pi_s)\) uniformly.
The residual series after the shell bound on \(ZQ_m\) is bounded by a constant times \(b_0(Z)\sum_m(1+m)^{-2}\).
With the smaller endpoint weight, the middle-third cuts remain distinct after translation to representative centers by freeness on ordered pairs.
The resulting factor proportional to distance in the squared estimate gains half a power, with short distances covered by \(b_0(Z)\).
Iteration to \(b_2\) proves (4), and density on the projected range gives uniqueness.

### The first limit block and the full kernel

The positive row representatives have uniformly small tails on both sides by the weighted bound.
For each fixed radius only finitely many representative and input vertex pairs occur, since \(ch^{-1}\) determines \(c,h\) when the input is \(oh\).
Thus the compactness proof of C1162 applies even as the kernels of \(B_s\) vary.
Coordinate convergence and uniform boundedness in the weighted Hilbert space give weak convergence there.
The operators \(Z_s\) are uniformly bounded by (4) since \(|B_s|_t^2=|A|_t^2+ke^{-2s}\).
Weak operator convergence on a further subsequence combines with norm convergence of the first blocks to give \(ZT=A\).
For fixed \(Y\), \(YZ_s\) represents \(YB_s\) and vanishes on \(\ker\pi_s\).
Lower semicontinuity and \(|YB_s|_t^2=|YA|_t^2+e^{-2s}|Y|_t^2\) give (7).

The weighted closure of the linear space of \(YA\) contains \(T\) by weak closedness.
On it \(\|Uv\|\le K|U|_t\|Tv\|\) extends by continuity from \(U=YA\).
Applying this to \(T-Y_0A\) gives \(\|Tv\|\le2\|Y_0\|\|Av\|\) for the stated approximation.
Hence \(Z\) maps the closed image of \(T\) boundedly below onto \(\operatorname{ran}p\), since the image is closed and contains \(\operatorname{im}A\).
For \(A=0\) one has \(T=0\) and the inequalities hold trivially.
Composing (7) with the inverse on this range proves the first half of (1).
One translated row with adjoint vector \(\xi\) at \(z\) gives the second half since \(\|p\xi\|\) is the distance to \(\ker A^*\).
Propagation enlarges the support radius by at most \(r\), giving the stated ball bound.

For \(F_D(x)=\mathrm t(\mathbf1_{(0,x]}(|D|))\), (3) gives
\[
                  F_T(x/b)\le F_A(x)\le F_T(x/a).
\]
Indeed the kernels agree, and projection of the positive low spectral space of \(|A|\) at \(x\) onto that of \(|T|\) at \(x/a\) is injective by the lower bound in (3).
Polar decomposition gives the trace inequality and the upper bound in (3) gives the reverse comparison.
Integration against \(dx/x\) near zero proves the logarithmic assertion since the input trace is finite.
These arguments require no preservation of the regularized rank in the first block.

### Angular cutoffs and the two approximations

The geodesic prefix covers each vertex at depth at least \(m\), and active centers for a given vertex have diameter at most \(2(c+\delta)\).
For a nonzero difference either endpoint is active, so the same bounded multiplicity up to a factor two applies to each pair.
Writing \(r=d(x,y)\) and \(L=l(y)-m\), the Lipschitz bound capped at one gives \(e^{\theta(r-L)}\) as an upper bound on the difference.
Including the weight costs at most \(e^{t(L+2c+2r)}\).
Since \(L\ge-c-r\), replacing \(-\mu L\) by \(-\mu|L|\) costs at most \(2\mu(c+r)\) in the exponent.
The coefficient of \(r\) becomes \(\theta+2t+2\mu=3\theta<\eta\).
The triangle inequality in the square sum over centers followed by C1162 (5) at \(\eta-3\theta\) proves (8).
Density extends it to ordinary square summable inputs, since convergence in each weighted output norm implies ordinary convergence.

Under condition 2 the projections \(p,I-p\) have ranges \(\overline{\operatorname{im}A},\overline{\operatorname{im}B}\), respectively.
The vectors \(\xi-Bh_i\) and \(Ag_i\) are in the required weighted domains and converge in ordinary norm to the same \(\zeta=p\xi\).
The first preserves \(A^*\xi\) exactly and the second is killed by \(B^*\).
Thus (8) permits both limits after applying (1), without assuming weighted decay of \(\zeta\).
Orthogonality recovers the whole squared norm of \(f_z\zeta\), and the support bound on \(d(x,z)\) supplies \(e^{-2tm}\) in (9).

In the truncated sum of (9), the coefficient contributed by the commutator at \(y\) satisfies
\[
     C_2\sum_{m=1}^N e^{2\beta m-2\mu|l(y)-m|}
     \le C_2 e^{2\beta\min(l(y),N)}
          \sum_{j\in\mathbb Z} e^{-2(\mu-\beta)|j|}.
\]
This is uniform relative to the displayed weight since \(\mu-\beta\ge t/2\).
The first term also sums uniformly since \(t-\beta\ge t/2\).
Multiplication by \(1-e^{-2\beta}\) therefore permits absorption for sufficiently small \(\beta>0\) independent of the center and \(N\).
Estimate (1) bounds the unweighted remainder and monotone convergence gives (2).

### Equivalence and source scope

Testing (2) on the finitely many basis vectors at \(o\) gives \(|p|_\beta<\infty\).
Conversely \(I-p\) supplies \(B\) under condition 1, and its identity columns and their translates supply condition 3.
From condition 3 separability allows countably many columns, and the common exponent \(u\) gives \(|B_i B_i^*|_{u/2}<\infty\) by the weighted product bound.
A positive summable combination in this norm converges in operator norm and has kernel \(\bigcap_i\ker B_i^*\) by its quadratic form.
Its closed image is the desired span, including the zero case.
In the untwisted torsion-free case each finite list has its own common exponent and integral rank at most \(k\) by C1165 (1).
A finite list of maximal rank spans the whole space of translates after closure, since adding a column gives nested image projections of equal finite trace.
Faithfulness forces equality.
For injective \(A^*\) one can take \(B=0\).
For weighted limits of images, applying (1) or (2) to differences gives convergence of the projected preimages in the claimed norm.
Ordinary continuity identifies their limit as the unique preimage orthogonal to the kernel.
All arguments allow the adjoint substitution since the weights are symmetric.

I checked the selected decisions against the relevant findings of [R1114](Yin_R_A1114_v1.md#finding), [R2113](Yin_R_A2113_v1.md#finding) and [R1116](Yin_R_A1116_v1.md#finding).
The variational method is documented in [BMM26, §4](../literature/BMM26/Yin_U001.md#the-variational-argument-in-4) and proved at the required graph scope in C1162.
The graph hypothesis matches [CO19, Proposition 3.3](../literature/CO19/readme.md#yin), and the assembly trace in [BCM04, Theorem 6.3](../literature/BCM04/Yin_U001.md#assembly-trace) has integral values in the torsion-free case used in C1165.
I relied on the reviewed ordinary rank theorem at that scope and did not re-audit the underlying assembly proofs.
I found no missing source input in the inspected argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2146 statement](../../claims/Yin_C_A2146_v1.md#statement) | All hypotheses and conclusions, including (1)–(3), adjoints, the ball estimate, all equivalences, image closures and omitted-zero logarithms. |
| [Finding](#finding) | [C2146 argument](../../claims/Yin_C_A2146_v1.md#argument) | Whole proof including (4)–(9), the orbit sums, domain checks, limiting factorization, complementary approximations and truncated absorption. |
| [Finding](#finding) | [C1162 decision](../../claims/Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Twisted graph setting and (4)–(14), including shell bounds, compactness across orbits, arbitrary centers, separators and projection moments. |
| [Finding](#finding) | [C2144 decision](../../claims/Yin_C_A2144_v1.md#decision-reviewed-weighted-division) | Rescaling and representation in (4)–(7), angular construction in (11)–(12) and spectral comparison in the injective Cayley graph case. |
| [Finding](#finding) | [C1165 decision](../../claims/Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Part 1 for finite column lists with a positive exponent in the ordinary torsion-free case. |
| [Finding](#finding) | [C58 statement](../../claims/Yin_C_A0058_v1.md#statement) | Comparison only with the earlier rational closure and exponential kernel projection result on finitely generated free subgroups. |
