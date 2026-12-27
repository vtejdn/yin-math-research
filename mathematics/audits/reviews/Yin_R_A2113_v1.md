---
author: Yin
---
# Weighted division, optimal graphs and the logarithmic tail

## Finding

At 2026-12-27T21:32 UTC I completed an independent mathematical review for Yin of the full statement and argument in [C2144 v1, initial decision](../../claims/Yin_C_A2144_v1.md#decision-initial), dated 2026-12-27T21:30 UTC.
I worked in a separate agent context and took no part in developing the proof.
I formed my findings from the fixed mathematics, the relevant [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the estimates in C1162 before checking the selected decisions and the scope of R1114.
I received no prior verdict on C2144, proposer discussion or drafts.

The argument proves (1)–(3), the variational and limiting assertions, and the examples with the stated quantifiers.
In particular the bounds on the multipliers are uniform over all optimizers and \(s\ge0\) at each fixed admissible \(t>0\).
The criterion involving \(t\downarrow0\) leaves determinant class unresolved in general, even for the injective torsion-free case considered here.
The review covers this Claim alone and leaves the full Task contract open.

### Representing rows

The right action on the Cayley graph is free on vertices even with torsion.
The polar isometry for \(A\) is unitary by faithfulness of the finite trace.
For \(B_s\) the rank is \(k\) by surjectivity, and \((A^*v,\epsilon v)\) describes precisely the indicated closed graph.
An allowed operator vanishes on all \((u,-\epsilon^{-1}Au)\), so its last block determines the asserted factorization with finite weighted norm at each finite \(s\).

In C1162 (7) take the optimizer \(W/\sqrt{ka}\), the test \(U/(\sqrt a|U|_t)\) for \(U\ne0\) and resolvent parameter \(\rho/(ka)\).
This gives exactly (5).
Taking the absolute value of a row operator at the identity preserves its column norms and every translated Gram form, so the test applies also to countable output labels.
The one-row test and Cauchy–Schwarz give
\[
 |\langle u,w\rangle|\le\|Du\|\|Ww\| .
\]
The translated adjoint rows of \(B_s\) detect its entire kernel complement.
The representing vectors on the closure of the range of \(W\) thus give (6), the two row identities and \(b_0(Z)\le |U|_t\).
At this point the row identities only require square summability.

The shell bound of C1162 applies to the scalar majorant of the blocks with either endpoint on a sphere.
The separated pairs with fixed displacement and one fixed radius have bounded multiplicity by C1162 (10).
For the first term of (7) the resulting factor in norm on the radius \(m\) shell is at most \(C(1+m)^p e^{-tm}\).
For the second, the two products in (13) of C1162 cost in total at most
\[
 C_p |W|_t b_p(Z)\sum_{m\ge0}(1+m)^{p+1}e^{-tm}.
\]
Indeed on the first part of the sphere one puts the polynomial weight on the scalar kernel of \(Z\) and pays \((1+m)^p\), while on the second part separation bounds \(1+|x|\) by a constant times \(1+d(x,w)\).
The series converges in Hilbert–Schmidt norm and has the asserted entries by rowwise Cauchy–Schwarz.
Monotone convergence in the cutoff on \(D\) now verifies the domain condition for \(f Z^*\delta_{x,j}\) in (6).

In the reversed rectangle \(m+|y|\le d(w,y)+2B_*\) on the support of \((1-f)(w)\mathbf1_F(y)\).
Thus the second split term costs at most \(C_p b_0(Z)b_{p+3}(\pi)\sum_m(1+m)^{-2}\).
Iteration of C1162 (14) from \(b_0(\pi)^2=k\) supplies this moment for every fixed \(p\).
The two endpoint estimates control the smaller endpoint weight, and the distinct middle-third cuts supply the extra factor proportional to the displacement length.
This raises the exponent by \(1/2\) after taking square roots, with short displacements covered by \(b_0(Z)\).
Iteration through \(b_2\) proves boundedness in (4), and density on the projected range gives uniqueness.

### Compactness and the loss of weight

The representer of \(B_s\) satisfies \(Z_s X_s=I\) by surjectivity and \(X_s Z_s=\pi_s\) on the closed image and its orthogonal complement.
This proves the uniform lower bound and closed range at finite \(s\).
The representer of \(Y B_s\) is \(Y Z_s\), giving (8).
Passing to positive identity rows uses a constant isometry on the active labels of both \(T_s\) and \(X_s\), since the second block is \(\epsilon X_s\).
Positivity controls both Hilbert–Schmidt tails from the weighted column bound.
Finite corners and the smaller exponential weights then give the claimed compactness.
The second limit block annihilates the dense range of \(A\).

The first limit block \(T\) belongs to the closed weighted span of the \(YA\) by weak convergence there.
At fixed \(\rho\) norm convergence suffices for (9), including the separate test \(A\).
Multiplication by \(\rho\) and spectral convergence give \(\tau(A\pi_{\ker T}A^*)=0\), hence \(\ker T=0\).
The test \(T\) consequently forces \(|T|_t^2\ge k\), equal to the a priori upper bound.
This proves strong convergence at exponent \(t\).
One fixed approximant \(YA\) then gives \(\|\pi_s-YZ_s\|<1/2\) on the subsequence and hence \(\|X_s-Y\|\le\|X_s\|/2\).
If the norms were unbounded, a sequence with norms tending to infinity would have \(s\to\infty\) by the bound on bounded \(s\)-intervals, contradicting this subsequence estimate.
The resulting uniform bound and \(Y=YZ_sX_s\) prove (10) without an adjoint test on the limiting closure.

Right translation moves (11) to every center.
Geodesic prefixes give coverage by the \(f_z\), and two active centers at depth \(m\) have distance at most \(2(c+\delta)\).
For a neighboring pair the Lipschitz bound in the separator metric gives the decay \(e^{-\alpha(|y|-m)}\) up to a constant.
The weight at \(x\) costs at most \(C e^{t(|y|-m)}\) when the difference is nonzero.
Finite propagation and bounded overlap therefore give (12).
For \(L=|y|\) the coefficient of \(\|\xi(y)\|^2\) in the weighted commutator sum is bounded by
\[
 C e^{2\beta L}\sum_{h\ge-\lfloor c+r\rfloor} e^{-2(\alpha-t+\beta)h},
\]
uniformly relative to \(e^{2\beta L}\) for \(0<\beta\le t/2\).
The first sum costs a bounded geometric series with exponent \(t-\beta\).
The factor \(1-e^{-2\beta}\) obtained from the left side permits absorption, and (11) controls the unweighted remainder.
Truncation is valid because convolution by \(A\) is continuous at weight \(t\).
Summing over rows proves (2), and the radius increases by at most \(r\) in (11).
The adjoint is injective by dense range.

Division applied to differences yields convergence of \(X_s\) along the subsequence at weight \(\beta\).
For products, scalar convolution of the two half-weighted block norms is bounded in \(\ell^2\) by C1162 (5) on one factor.
For \(C_s=X_s^*X_s\), the conjugation error has scalar majorant bounded by \(\gamma |g|e^{\gamma|g|}\|(C_s)_g\|_{\rm HS}\).
The gap between \(\beta/4+\gamma\) and \(\beta/2\) gives the uniform \(O(\gamma)\) bound.
The uniform lower bound on \(C_s\) permits inversion, and testing at the identity and increasing the cutoff gives exponential control of the inverse.
The projection formula now proves (1) and norm convergence of the projections on the same subsequence.

### Variational values and both limits

The coisometry \(Q_s^{-1/2}B_s\) reduces the resolvent pairing to \(Q_s^{1/2}(H_s+\rho I)^{-1}Q_s^{1/2}\), tending in norm to \(C_s^{-1}\).
This gives (13) with equality at \(X_s\) by the bound \(k\).
The traced logarithm has the stated derivatives by cyclicity.
On a segment bounded above by \(M I\) its second derivative is at most \(-\|N\|_{2,\tau}^2/M^2\), by multiplying the conjugated increment on both sides by the square root of the segment matrix.
Thus the tangent comparison gives both the maximizing property and the asserted quadratic deficit.

The two tests at \(s<u\) bound the slope of \(V\) in the variable \(-e^{-2s}\) between \(|X_s|_t^2\) and \(|X_u|_t^2\).
The squared norms are nondecreasing for every selection of optimizers, so the partition sums give exactly \(V_R-V_0=2\int_0^R h_s(t)\,ds\).
The operator bounds give (3).
Differentiation along the congruence path gives \(\tau\log H_R=V_R+\tau\log Q_R\), and \(\tau(H_R)\le k\) gives the sign in (14).
The graph projection has lower diagonal block \(e^{-2s}Q_s^{-1}\).
Its doubled trace differentiates \(-\tau\log Q_s\), whose extended limit detects the negative logarithm by spectral integration and injectivity.
The two inequalities for \(T^*T\) give the stated distribution bounds by injective projection of spectral subspaces, including the closed endpoints.

The quadratic deficit yields uniqueness at fixed \(s\) and the Cauchy bound \(\|C_u-C_s\|_{2,\tau}^2\le 2M^2(V_\infty-V_s)\) for \(u\ge s\).
The uniform exponential tails upgrade convergence in \(\|\cdot\|_{2,\tau}\) to operator norm convergence.
For (15), the single-row test passes to the limit in (13).
Conversely finite truncations of the rows of \(X_s\) and summation give \(\tau(D'C_\infty)\le k\), so strict concavity gives the unique maximizing inverse.
At fixed finite \(s\), positive polynomial approximants of \(Q_s^{-1/2}\) have finite support and recover the lower bound in (16) after taking \(t\downarrow0\) first.
The upper bound follows from (14).
Taking a supremum over finite \(s\) in the lower bound and using the common upper bound gives the extended limit for \(V_\infty\).
Adjacent slopes squeeze \(h_s(t)\) to \(p_s\) for \(s>0\).
Subtracting the finite value \(V_R(t)\) before passing to the limit gives (17) even for an infinite tail.
The test \(I_k\) yields \(V_0(t)\ge-|A|_t^2\), uniformly bounded below on the stated weight interval.
This proves both directions of the uniform integral criterion.

### Equality cases and limits of the estimates

In the cyclic orbit calculation the coefficient at the central edge cancels because \(q^0=1\).
The positive half-line diagonal of \(J\) is \((uv/r)[q^n-1+r^2(q^{n+1}-1)]\).
The root equation gives the asserted diagonal, and reflection adds exactly \(q^n(q-1)(u^2+\epsilon^2-v^2)>0\).
Both internal cross terms agree with (20).
The discarded orbit factor is strict on any nonzero row off the identity orbit.
Thus equality requires the single forward geometric sequence, which is admissible since \(qr^2<1\).
The proposed multiplier has Gram \(D_0^{-1}\), and the matrix paired with \(Y^*Y\) in the resolvent test is bounded above by its limit \(D_0\).
For any optimum the two reciprocal trace bounds force equality by faithfulness.
For diagonal inputs the same argument with trace \(k\) makes the constant coefficient columns an isometry after division by the displayed invertible diagonal multiplier.
This proves the assertion about all optimal image projections.

For \(u=v=1\), the root equation gives \(r^{-1}-qr=\sqrt{(1+q+\epsilon^2)^2-4q}\).
Taking the weight limit gives the stated \(p_s\), with the endpoint by continuity.
For \(M_N\) the singular value product is one and the larger singular value is at least \(N\).
Since \(\|I-S\|\le2\), the smaller channel of \(A_N\) contributes a full trace unit in \([0,2/N]\) after the constant unitary changes of coordinates.
The lower bound on the negative part allows the coefficient sum to grow.

In (21) the two telescoping sums use disjoint tails of the difference sequence and cost at most \(\sum_{j\ge0}e^{-tj}\) each in the respective weighted norms.
Iteration gives the stated upper bound and the sampled smooth function forces growth at least \(c_d t^{-d}\) even with an unweighted left side.
The Haar integral scales as \(\epsilon^{1/d}\) since \((1+x^{2d})^{-1}\) is integrable.
At fixed \(t\), \(h_s(t)^\nu=O_{d,t,\nu}(\epsilon^{2\nu})\), which excludes a common exponent by taking \(d>1/(2\nu)\).
Each separate logarithm remains integrable.

### Source scope

I found no missing substantive source input.
I checked the required estimates in C1162 directly and confirmed that [R1114](Yin_R_A1114_v1.md#finding) covers its argument through (14).
The BMM26 source unit identifies the original variational construction in arXiv v1, §4, including Lemma 4.1 and Proposition 4.2.
I used this recorded source inspection for attribution without a new audit of the paper.
The three other comparisons below supply no premise for weighted division or its consequences.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2144 statement](../../claims/Yin_C_A2144_v1.md#statement) | All hypotheses and conclusions, including torsion, (1)–(3), the two limits and both families of examples. |
| [Finding](#finding) | [C2144 argument](../../claims/Yin_C_A2144_v1.md#argument) | Whole proof (4)–(21), including the domains of the row tests, all uniformity assertions, the trace comparisons and the equality and sharpness cases. |
| [Finding](#finding) | [C1162 decision](../../claims/Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Untwisted Cayley graph case of (4)–(14), including shell bounds, compactness, the scaled optimizer, separator geometry and iteration to arbitrary fixed polynomial moments. |
| [Finding](#finding) | [BMM26 U001](../literature/BMM26/Yin_U001.md#the-variational-argument-in-4) | Source of the variational method through C1162, including the one-row test and the range projection inequality. |
| [Finding](#finding) | [C1165](../../claims/Yin_C_A1165_v1.md#assembly-and-ranks) | Comparison only with the use of the trace of a reduced algebra projection for torsion-free integral ranks. |
| [Finding](#finding) | [C1352](../../claims/Yin_C_A1352_v1.md#an-integral-example-forcing-the-defect-for-all-choices) | Comparison only with a forced defect of a local compression. |
| [Finding](#finding) | [C1354](../../claims/Yin_C_A1354_v1.md#statement) | Comparison only with an obstruction for scalar cutoffs in the original marking. |
