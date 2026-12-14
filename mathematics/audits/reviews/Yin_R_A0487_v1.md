---
author: Yin
---

# Independent review of relative property (T) from a central Fourier coefficient

## Finding

At 2026-12-14T02:24 UTC I completed my mathematical review for Yin of the [open C544 v1 candidate](../../claims/Yin_C_A0544_v1.md#decision-initial) dated 2026-12-14T02:17 UTC.
The unfiltered Git blob was `98bc15f9adfc921e06ebc7997821d0a31b5111bc`.
The fixed supporting arguments were in the checkout at `09b188fb6bcf47df0ae62886940b0b723e3a18e6`.
I received the locator, hash and review assignment in a separate agent context without development dialogue, defenses or prior verdicts.
I had no part in developing the proof.
I formed my first findings from the candidate, the questions and the mathematical inputs before consulting the earlier reviews of those inputs.

**Verdict.** The whole argument establishes both parts of the statement, including the uniform lower bound, the row and column variant and the alternative chosen separately at each element.
For [A0003](../../tasks/Yin_T_A0003_v3.md#contract) it gives complete deletion on the indicated finitely generated torsion-free groups with finite denominator.
The proof leaves open the case of a cyclic subgroup with relative property (T) where the determinant exclusion is unavailable.
It gives no general lower bound for [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

### The two spectral projections

Under (4) the words \(W^jZ^n\) form an orthonormal basis of the trace Hilbert space of the generated algebra.
Indeed commutation only introduces phases and their span is a weakly dense unital star algebra.
The trace is faithful and normal, so the meet computed there by decreasing powers of a compression also gives the ambient meet.
The action of \(Z\) on the \(j\)-th summand is multiplication by \(\lambda^j x\).
The action of \(W\) becomes multiplication by the circle variable after Fourier transformation of \(j\).
Invariance makes \(1_B(Z)\) act by \(1_B(x)\) on every summand.
The trace pairing of functions of \(W\) and \(Z\) factors by (4), first for trigonometric polynomials, then by continuity in the two trace Hilbert norms.
This gives the trace \(\delta |B|\), including for finite-order rotations.

The total weight in (6) tends to \(\int_0^1-\log t\,dt=1\), and is bounded above by this integral.
For mode \(n\) with \(\lambda^n\ne1\), both one-sided sums are bounded after normalization by a constant times \((\log R)/(R|1-\lambda^n|)\).
The other modes are exactly those retained by coset averaging.
Density now gives \(L^2\) convergence, and the conull convergence set of a subsequence can be intersected over all integer translates.
This permits the later choice of \(j_0\) depending on the sequence at \(x\).
No convergence rate uniform in \(\lambda\) or \(n\) enters the conclusion.

On a fiber in the meet, the Fourier function on the arc is integrable by Cauchy–Schwarz.
In the inverse integral replacing \(j\) by \(v\in\mathbb C\) yields an entire function by domination on compact sets, with growth bounded by the stated exponential.
For \(F(j_0)\ne0\) each zero \(v\) strictly inside the disk contributes \(\log(R/|v-j_0|)\) in Jensen's formula.
In fact the mean of \(\log|R e^{it}-(v-j_0)|\) is \(\log R\) by the [linear factor formula in Den09, §1](../literature/Den09/Yin_U001.md#mahler-conventions-and-singularities).
After removal of the zeros with multiplicity the logarithm of the modulus is harmonic for radii avoiding boundary zeros.
The mean of \(\pi\delta R|\sin t|\) is \(2\delta R\), and approaching a radius from below gives (7) also at boundary zeros.
The prescribed integer zeros alone give \(r_E(\lambda^{j_0}x)=r_E(x)\le\delta\) in the limit after division by \(2R\).
This contradicts strict inequality on \(B\) and proves (5).

### Separation of the fiber dimensions

The Fourier transform along the central cyclic subgroup sends \(z\) to \(x\) and the trace to the integral of the twisted regular vector traces.
The kernel projections disintegrate by taking the decreasing limit of \((I+nA^*A)^{-1}\).
Pairing with the central \(z^{-1}\) eliminates the expectation, so the first coefficient of the normalized nullity \(u\) has modulus \(a\).
If \(m=0\) then \(u=1\) and \(a=0\).
For \(a>0\), \(a\le1\) implies \(c\ge4\), \(0<\beta\le1/8\) and \(0<\delta=\beta/4<1/2\).

Since \(\lambda\ne1\), averaging a first character on each rotation coset gives zero.
The integrated conditional variance \(\int |u-r_u|^2\) thus dominates \(a^2\) by orthogonal projection.
The conditional squared difference of the two independent samples has mean twice the conditional variance, and symmetry gives half of this for the squared positive part.
The contribution from \(U'-U<a/2\) is at most \(a^2/4\), while the integrand is at most one everywhere.
On the remaining event take \(j=\lceil cU\rceil\).
Then \(cU+2\le cU'\le c\), so \(0\le j\le c-1\) and \(j+1\le cU'\).
Some pair of levels therefore has integrated product of the two conditional probabilities at least \(3a^2/(4c)\).
Outside \(B\) this product is at most \(\beta/2\), giving \(|B|\ge\beta/2\).
Both densities on \(B\) exceed \(\delta\) strictly.

In the central amalgam the original group embeds and the quotient by \(\langle z\rangle\) is \((L/\langle z\rangle)*F_{l+k}\).
The fresh letters are free Haar unitaries in the twisted fibers since nonempty alternating reduced quotient words have zero vector trace regardless of their scalar phases.
This applies successively with all earlier letters included and allows torsion in \(L\).
In [C7, (4)](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) the relevant base is the scalar matrix algebra in the input size.
For a nonzero common kernel the support of its expected projection is a nonzero scalar matrix projection.
A nonzero column of that projection gives a nonzero polynomial in the fresh Haar unitary after applying the new row, hence full row rank.
Thus the common nullity is at most the old nullity minus one, and adding a row can remove at most one.
This proves the positive-part rule including the endpoint one, with the same argument as [R201 v2](Yin_R_A0201_v2.md#free-rows-scalar-kernels-and-the-fixed-matrix) and [R484](Yin_R_A0484_v1.md#from-a-central-dimension-to-the-two-symbols).

The kernel of \(V\) on \(\ker T\) is the joint kernel after the last \(k\) rows.
Polar decomposition yields the rank difference \((cku-l)_+-(cku-l-k)_+\) for its image, with unnormalized trace.
At \(l=kj\) this is zero on \(B_0\) and \(k\) on \(B_1\), also for \(j=0\) and at both level endpoints.
Faithfulness gives the asserted zero and identity projections there.
Matrix regularity puts \(p\) over the actual regular closure.

### The Gaussian action and the commutator

The extension acting trivially on the new letters respects all their relations with \(z\).
The closed orbit span is separable, even inside a nonseparable representation.
The complex linear Gaussian coordinates have zero pseudocovariance and covariance given by the Hilbert space inner product, so the given unitaries preserve their joint laws.
On the orbit product the point action \((g\omega)_h=\omega_{g^{-1}h}\) sends the identity coordinate under pullback by \(g^{-1}\) to the \(g\)-coordinate.
Thus the phase \(W\) has Haar distribution and transforms by \(\lambda\) under \(z\).
Even when \(\lambda\) has finite order, the group exponent \(j\ne0\) in \(W^iZ^j\) gives trace zero because \(z^j\ne e\).
This verifies both conditions of (4) in the faithful tracial crossed product of [C540](../../claims/Yin_C_A0540_v1.md#crossing-an-event-boundary).

The two half-plane tests defining the sector have null boundaries.
For either one the two standardized real coordinates are distributed as \(X,\cos\theta\,X+\sin\theta\,Y\) for independent real standard Gaussians and the real angle of the unit vectors.
Opposite signs occupy two arcs of length \(\theta\) in a uniform direction.
This gives \(\theta/\pi\le\sin(\theta/2)=\|v-v'\|/2\), also for coincident or opposite vectors.
A union bound gives (8) without a factor depending on the sector width.

Write \(S=\sum_i\|\pi(s_i)\xi-\xi\|\).
Subadditivity by entries gives \(\operatorname{rk}(\partial T)\le cS\) since all new powers commute with \(D\).
For \(P=\pi_{\ker X}\), \(X(1-P)DP=-(\partial X)P\).
Left multiplication by \(X\) preserves the rank of \((1-P)DP\) by equality of the kernels before and after that multiplication.
The opposite block of \(D\) is its adjoint, so \(\operatorname{rk}(\partial P)\le 2\operatorname{rk}(\partial X)\).
Taking complements and adjoints gives the same estimate for left supports.
As \(\partial V=0\), applying both inequalities gives (9).

In the group von Neumann algebra \(1_B(Z)\) commutes with \(p\), while invariance of \(B\) makes it commute with \(D\) in the larger algebra.
Consequently if \(v=D_Bv\) and \((1-D)pDv=0\), then both \(pv\) and \(v-pv\) lie in the range of \(D_B\).
The two uses of (5), amplified by the identity of size \(k\), force these two orthogonal components to vanish.
The right support of \((1-D)pD_B\) is therefore \(D_B\).
Its rank is bounded by the rank of \(\partial p\) since it is a compression up to sign.
This gives
\[
  k\beta^2/8\le k\delta |B|\le 4cS,
  \qquad S\ge k\beta^2/(32c)=m\eta .
\]
The lower bound uses the two zero meets and does not require the separate spectral projections for \(B_0,B_1\) to commute with \(D\).

For the variant let the extra left and right diagonal letters be \(r_a,t_b\).
The new kernel is conjugated by the adjoint of the right diagonal unitary.
By subgroup inclusion and centrality, trace pairings with every function of \(z\) are unchanged, hence so is \(u\) almost everywhere.
Multiplication on both sides preserves distinct labels within each entry.
Choose \(\pi(t_b)\xi=\xi_b\) and \(\pi(r_a)\zeta_a=\xi\), which is possible independently because \(\pi(z)\) is scalar.
Then the displacement at \(r_as_it_b\) is exactly \(\|\pi(s_i)\xi_b-\zeta_a\|\).

### Removing the scalar restriction

A strict failure of (3) gives a squared displacement sum below \(m\eta^2\).
Spectral cuts of \(\pi(z)\) away from \(1\) increase strongly to the identity since the fixed space vanishes.
After one cut and normalization the sum remains below a fixed \(b<m\eta^2\).
Each finite partition of that compact set gives an average of the corresponding normalized sums by orthogonality and commutation.
Choose a piece of positive vector mass with sum at most \(b\) for each mesh tending to zero.
Compactness and countability give a limiting point \(\lambda\ne1\) and pointwise convergent vector coefficients on a common subsequence.
Every finite Gram matrix stays positive in the limit.
The cyclic representation thus obtained has \((\pi(z)-\lambda)\xi=0\) on its cyclic vector by the shrinking spectral supports, and centrality extends this to all its translates.
Cauchy–Schwarz gives \(S\le\sqrt{mb}<m\eta\), contradicting the scalar estimate.
Taking tolerance \(\eta/2\) handles the non-strict test convention of [C533](../../claims/Yin_C_A0533_v1.md#statement).

### The class coefficient and the applications

A central bounded operator has square-summable coefficients constant on conjugacy classes.
For a finite class \(C\) the coefficient of \(T_G(Q)\) is the pairing of the ordinary diagonal sum with \(|C|^{-1}\sum_{h\in C}h^{-1}\), a central contraction.
Left supports of regular matrix approximants converge to \(Q\) in rank by C417, (8).
A projection difference has norm at most one, so its trace norm is bounded by its rank.
Thus the same class pairing is nonzero for some regular projection.
The coordinate map on the finite kernel system of [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) has that projection as left support.
Its kernel within the system is the auxiliary kernel obtained by zeroing the selected coordinates.
Taking traces on all central cuts gives C409, (7), so one of those two group-ring kernel projections has nonzero pairing.

Put \(H=C_G(z)\) and let \(P\) be that kernel projection.
The coset matrix \(\rho\) on the left cosets \(uH\) takes the original operator and its kernel projection to the restricted operator and its kernel projection.
For each scalar diagonal entry \(y\) the diagonal coset block is \(\mathbb E_H(u^{-1}yu)\).
Thus
\[
  \operatorname{tr}_H(z^{-1}\rho(P))
   =\sum_{uH}\operatorname{tr}_G((uzu^{-1})^{-1}P)
   =|C|\,\widehat{T_G(P)}(z)\ne0.
\]
There is no index normalization.
Only now do we need a countable group, and \(L\) generated by \(z\) and the finitely many restricted labels suffices.
Right cosets preserve the regular trace and kernel, and \(z\) is central in \(L\).
The finite test on \(L\) works in both overgroups by restriction, with no countability or normality requirement on the larger pair.

For the other exclusion I reuse [R393](Yin_R_A0393_v1.md#determinants-and-center) for C451 and [R392](Yin_R_A0392_v1.md#trace-pairing) for its coefficient transfer.
On \(H^{2^j}\) the diagonal element is central of infinite order.
The hypothesis on \(H^{2^{j+1}}\) forces the sum of squares in C451, (4), to vanish by letting the off-diagonal exponent grow.
These adjacent levels give exactly the integral tests required by [C450](../../claims/Yin_C_A0450_v1.md#passing-through-coefficient-fields) for each field adjunction.
This covers the complex restricted matrix and contradicts the displayed coefficient independently of the test for relative property (T).
Either exclusion can therefore be used for each element separately.

The torsion elements in the finite conjugacy center form a locally finite subgroup by the argument of C412.
Indeed each finite list generates a group whose center has finite index \(q\).
The determinant of left translation over the group algebra of this center has finite image on the group since the generating images commute and have finite order.
It sends a central element to its \(q\)-th power, making the finitely generated center torsion and hence finite.
The subgroup expectation onto \(M_{\Delta^+(G)}\) retains every surviving coefficient, proving (2).
For torsion-free \(G\) all these dimensions are constant.
In C409, (2)–(3), with both groups \(G\), every character then sees the same additive nullity group.
Their common finite denominator is the scalar nilpotence index of \(R_G\), and a finite index would force a common grid even if \(d(G)\) had been infinite.
This is the final implication of C417, requiring no filtration assumption.

Finite \(d(G)\) bounds all finite subgroup orders by the traces of their averaging projections, making the locally finite subgroup finite.
The trace gap \(1/d(G)\) gives rank closedness and a finite splitting into simple right ideals.
Each central block identity is a projection fixed by the central expectation, hence lies in \(\mathbb C\Delta^+(G)\subseteq D_G\).
I checked the implication from condition 2 to 1 in C412 with [R354](Yin_R_A0354_v1.md#from-inequalities-to-actual-inverses).
On each nonzero block the polynomial compression after copying by its size has full column rank there, and adding the complementary block identity makes its Gram matrix invertible by positive pivots.
Recovering the supports and then relative inverses gives \(D_G=R_G\).
In the torsion-free case only one block survives.
In size \(n\), equivalence gives primitive ranks \(1/n\), and diagonal reduction gives only multiples of \(1/n\).
The coordinate formula and inclusion of all group-ring kernels identify the generated group with \(\Lambda(G)\), hence \(n=d(G)\).

The original [R165](Yin_R_A0165_v1.md#group-algebra-criterion) was a self-review.
I checked the required C131 v1 equivalence directly in the affiliated algebra \(U_G=L^0(M_G)\).
Epicity gives the equalizer identity for \(R_G\) in \(U_G\otimes_{\mathbb CG}U_G\), and the dominion property for regular rings gives the converse.
Balancing telescopes along generators and inverses.
Clearing both outer legs together with the same affiliated \(u\) and negating the resulting finite-rank tuple gives the sign \(sP_e b-aP_e t\).
Conversely both Hilbert space tensor factors of each finite-rank summand belong to \(U_G\), so balancing and cancellation by the two outer units recover the equalizer identity.
Thus the existential equation detects \(R_G\) for each finite marking and every \(u\), giving the asserted deletion when the closures agree.

### Source coverage and limits

I found no missing substantive mathematical input.
I used the recorded source inspections at the editions and scopes below and checked their applicability without re-auditing the external proofs.
For the scalar matrix base of C7, adjoining the complementary expected support makes the expected common kernel invertible by finite dimensionality.
This meets the hypothesis in BBL21, Theorem 3.5(vii), with the [preprint trace calculation](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) and [R20 v13](Yin_R_A0020_v13.md#whole-finding).
The Den09 attribution above concerns just the linear factors, with the disk argument supplied locally.
The Gaussian angle calculation uses only rotational symmetry in a real plane.
The projective comparison of C540 is a comparison of hypotheses and conclusions, with no projective rigidity input here.

KLS17, Definition 2.1, uses the diagonal sum convention.
Each generator of the lattice in Definition 1.2 has central trace supported on torsion classes, while (2) specifies only support.
In particular the argument supplies no scalar integrality or finite denominator for the torsion-free question.
I make no novelty claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0544_v1.md#decision-initial) | Open candidate at the inspected hash, including all declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0544_v1.md#statement) | All groups, the finite test, both exclusions and the consequences for the closures, index and deletion. |
| [Finding](#finding) | [Quantitative test](../../claims/Yin_C_A0544_v1.md#a-quantitative-test-in-the-central-case) | Arbitrary and scalar central actions, constants and simultaneous row and column choices. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0544_v1.md#argument) | Whole proof, (4)–(10), spectral extraction, class transfer, applications and comparison. |
| [Finding](#finding) | [C533](../../claims/Yin_C_A0533_v1.md#statement) | Pop07 arXiv v8, Definition 4.1 (4.1.1), p. 32, as inspected in [R476](Yin_R_A0476_v1.md#source-coverage), for the test convention. |
| [Finding](#finding) | [C540](../../claims/Yin_C_A0540_v1.md#crossing-an-event-boundary) | Faithful crossed product, group trace and event commutator ranks. |
| [Finding](#finding) | [C540 comparison](../../claims/Yin_C_A0540_v1.md#relative-property-and-projective-comparison) | Cyclic Gram kernel construction and scope of the comparison. |
| [Finding](#finding) | [C541](../../claims/Yin_C_A0541_v1.md#producing-the-two-sets-of-characters) | Twisted fibers, free cyclic rows and amplification to the last block of rows. |
| [Finding](#finding) | [C354](../../claims/Yin_C_A0354_v1.md#the-regular-trace-at-a-central-character) | Regular traces and freeness in the central fibers. |
| [Finding](#finding) | [C377](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | DW13 arXiv v3, Proposition 3.7, Corollary 3.9 and Remark 3.13(ii), pp. 23 and 25, for vertex inclusions and normal forms. |
| [Finding](#finding) | [C248](../../claims/Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Drop of nullity by one down to zero at each fresh row. |
| [Finding](#finding) | [C7](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Identity (4) for free tracial fibers with scalar matrix base. |
| [Finding](#finding) | [BBL21](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface) | arXiv v2, pp. 6–8, meet and trace formulas at zero for invertible expected kernel. |
| [Finding](#finding) | [C373](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Trace-preserving subgroup inclusion, actual supports and inverses. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Projection approximation by left supports in rank. |
| [Finding](#finding) | [C417 comparison](../../claims/Yin_C_A0417_v1.md#center-valued-comparison) | From constant center-valued ranks to the index and denominator. |
| [Finding](#finding) | [C399](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Coordinate images, trace groups and semisimplicity at finite denominator. |
| [Finding](#finding) | [C409](../../claims/Yin_C_A0409_v1.md#central-supports-and-dimension-differences) | Difference (7) for the full center. |
| [Finding](#finding) | [C409 index](../../claims/Yin_C_A0409_v1.md#statement) | Equations (2)–(3) with the trivial quotient, including infinite index. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#statement) | Direct-power determinant exclusion applied on the centralizer. |
| [Finding](#finding) | [C451 transfer](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Class sum, finite denominator and deductions from Fourier support. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) | Central identities imply equality of closures under finite denominator. |
| [Finding](#finding) | [C412 torsion](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Local finiteness of the torsion subgroup and finiteness under bounded orders. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#statement) | Unrestricted equation for finite markings and arbitrary affiliated elements. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Journal §§3–4, actual regular closure and matrix regularity. |
| [Finding](#finding) | [JZ19 equalizer](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Propositions 4.1, 4.2 and 6.1 for epicity and dominion. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-conventions-and-singularities) | arXiv v1, §1, pp. 1–2, circle mean of a linear factor in the local Jensen calculation. |
| [Finding](#finding) | [KLS17](../literature/KLS17/Yin_U001.md#center-valued-trace-and-dimension) | Journal Definition 2.1, p. 664, normalization. |
| [Finding](#finding) | [KLS17 lattice](../literature/KLS17/Yin_U001.md#the-permitted-trace-lattice-and-the-conjecture) | Journal Definition 1.2, p. 661, comparison only. |
