---
author: Yin
---

# Independent review of the finite circuit logarithm in C3019 v1

## Finding

At 2027-01-02T04:21 UTC a separate agent for Yin, uninvolved in developing the proof, checked the entire [statement](../../claims/Yin_C_A3019_v1.md#statement) and [argument](../../claims/Yin_C_A3019_v1.md#argument) of C3019 v1.
This initial review used the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the indicated mathematical inputs, without development discussions, assessments or earlier project review findings.
I find both (1) and (2) supported at the stated scope, including the two directions of the inverse moment assertion.
I checked the new reasoning and the applicability of the cited inputs, taking the upstream results at their specified scopes.
In particular this does not independently reconstruct the existence of the arithmetic inputs behind [C1114](../../claims/Yin_C_A1114_v1.md#effective-small-spaces) or review the full Task.

### Global inverses and the marker equations

For (3), a tail of order \(a\) gives every positive moment of order less than \(a\), and Markov's inequality gives the converse implication for existence of an exponent.
The discarded dimensions for the sum at \(2R\) and the product at \(R^2\) are each bounded by the sum of the two discarded dimensions at \(R\).
For \(UV\), let \(E=\mathbf1_{[0,R]}(|V|)\) and \(F=\mathbf1_{(R,\infty)}(|U|)\).
Inside the range of \(E\) the extra restriction to \(\ker(FVE)\) costs at most the trace of \(F\) by polar decomposition, including for rectangular blocks.
The restricted vectors lie in the initial domains, so the strict spectral comparison in [C448 (4)](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) applies to the closures.
This gives effective constants and at worst halves the smaller exponent for a product.
Polar decomposition preserves the nonzero singular law under adjoints.

The [address flips of C491](../../claims/Yin_C_A0491_v1.md#a-bit-and-its-two-directions) use the Haar law of the product of the two free involutions.
The sine and chord bounds give exponent one for the flip and cyclic denominators.
For a degree-one contraction the distinct powers are orthogonal in trace, so the squared \(L^2\) norm of the resolvent at \(r=1-u\) is at most \(1/(2u-u^2)\).
The image under \(I-rU\) of the small spectral space at \(u\) has unchanged dimension and the resolvent expands every vector there by at least \(1/(2u)\).
The resulting dimension bound \(4u\) excludes a kernel and gives (3) for the affiliated inverse.

In the [first read](../../claims/Yin_C_A0491_v1.md#computing-a-power-by-a-cyclic-shift), the shift is cut just before the next mark, so a gap \(j\) leaves precisely the term \(V_0^{j-b}(\rho p_{00})^j\).
Right multiplication by the initial mark removes even the sector with no marks.
The preceding mark recovers the initial pattern from the image pattern, including when a string has shorter period.
Thus cross terms vanish in \(W_0^*W_0\), and each surviving coefficient is the product of the \(j\) successive column projections.
Thus \(p_1\) is a projection on the entire space, its row translates commute, and on \(\Pi_0\) it gives the full row product.
The [second read](../../claims/Yin_C_A0491_v1.md#reading-the-addresses-with-two-additional-cyclic-shifts) uses a unitary choice on complementary time projections followed by a rotation.
The relevant circle action fixes the mark and the conjugated cut in each read and fixes the mark in each return equation.
Consequently all four denominators are covered globally by the contraction estimate.
The [list formulas](../../claims/Yin_C_A0491_v1.md#an-operator-with-fixed-formulas) use adjoints for inverse labels on the selected pattern and need no inversion of a newly read sum.

For the [return identity of C735](../../claims/Yin_C_A0735_v1.md#one-position-per-period), the actual inverses just checked agree with the relative inverses.
On the marked sector with \(k'\) marks the successive gaps add to \(b\) after \(k'\) steps, giving \(U^{k'}=V^{b(1-k')}\).
For \(k'=1\) the second equation vanishes there.
For \(k'\ge2\) every gap is strictly less than \(b\), so every positive power of \(U\) has only strictly negative degrees, also after the second stage is restricted to \(\Pi_0\).
The normalized spectral law is Haar on each such nonzero sector.
The Gram there has the squared chord law, while on unmarked inputs it is the identity.
This gives the uniform exponent \(1/2\) for the inverse off the joint kernel.

The [stack in C1114](../../claims/Yin_C_A1114_v1.md#an-injective-template) has both tests zero on \(P\), and the list evaluations reduce \(P\).
The first Gram kills \(\Pi_0\), and the second reduces \(\Pi_0\) and kills \(P\) there.
The two retained Grams on \(I-\Pi_0\) and \(\Pi_0-P\), together with the identity on \(P\), therefore give a block lower bound for \(S'\).
The discarded forms are positive on the common domain.
Intersecting the low spectral space with finitely many domain cutoffs costs dimension tending to zero.
No nonzero vector in the resulting space lies in the spectral space of the lower bound strictly above the same threshold.
This justifies the comparison even for the unbounded sum.

### Linearization, trace and effectiveness

In [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) the product operation has a triangular auxiliary system with the intermediate identity pivot.
Inversion uses the old full matrix, whose inverse involves the old auxiliary inverse and the inverse of precisely the gate input.
Hence (3) propagates to \(a^{-1}\) through a fixed number of operations, independent of all list lengths.
Compression by \(\operatorname{diag}(I,I-P)\) and addition of the orthogonal identity on \(P\) give \(H'\) of norm at most \(\max(1,\|H\|)\).
Its Schur complement is \(S'\) even without commutation between \(P\) and the individual blocks.
Block inversion gives (3) for \(H'^{-1}\), so the negative logarithmic part is bounded by \(C_0/a\) for its tail constants and the positive part by the fixed size times the logarithm of the norm bound.
Only the comparison matrix expands the variable finite product of marker projections.

The [word tests in C1114](../../claims/Yin_C_A1114_v1.md#groups-and-word-problems) recover the list word in the free projection and test the residual direct factor after lifting it.
This suffices for exact rational power traces in the ambient group using the supplied input word algorithm.
Integrating the inverse tail up to \(\epsilon\) bounds the truncation error by \(C_0\epsilon^a/a\).
The binomial average has mean argument \(x\) and standard deviation at most \(M/(2\sqrt{n'})\), giving the asserted error after multiplication by the Lipschitz bound.
The fixed summed trace multiplies the uniform approximation error by the matrix size.
No query about small singular values of \(A\) enters this computation.

For the logarithmic ring I accept [HS07, author edition, pp. 3–7, Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6](../literature/HS07/Yin_U001.md#affiliated-logarithms) at the recorded scope, including the corrections there.
I checked its hypotheses and use through that source unit and [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), without independently auditing the original paper.
The normalized log determinant of each corner is multiplied by its trace mass, and a shear and its inverse are sign conjugates in the ring, hence have log zero.
Both \(\ell(a)\) and the log of \(S\) off \(P\) are finite by the two-sided logarithmic estimates.
The common contributions can thus be grouped as \(\ell(H')\) even if \(\ell(H)=-\infty\).

On \(P\) the short orbits contribute identities and the cut in the full orbits makes the lower pivot unit triangular in time.
The final shift cancels the elapsed \(T\) shifts, leaving the starting block of C1114 (3).
The uncut address units have diagonal mass \(1/D\) and are independent of the input group.
The two logs of the finite similarity factors cancel since each factor and its inverse has a positive moment.
The circle identity used in [C3012](../../claims/Yin_C_A3012_v1.md#argument) applies to \(z\) by infinite order.
Indeed the integrable mean of \(\log|1-z|\) is zero since \(1-z^2=(1-z)(1+z)\) and all three absolute values have the same law.
The [acyclic gate and copy equations](../../claims/Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) have unit triangular pivot, preserving injectivity and the log, as does identity padding in either size convention.
Thus the starting block is injective, which together with the complementary estimate and the auxiliary pivot proves injectivity of \(Y\).
One start per full orbit gives mass \(\pi c_t/T\), and the Gram doubles the log, yielding exactly the multiplier \(2\beta/D\) and correction \(r\log a_0+\ell(H')-4d\beta\log 2\).
The [time construction](../../claims/Yin_C_A0491_v1.md#recording-the-times-by-permutations-of-independent-bits) and the marker mass bound give the claimed lower bound, including \(n=1\) where \(D=2\).
The correction is effectively bounded since \(d\beta\le1\), and the finite pattern counts are computable.

### Inverse moments and the sequence

The inverse of each Schur complement occurs as a corner of the full inverse, and the reverse implication uses the block inverse formula with the controlled pivots.
The Gram inverse on \(P\) has the squared singular law of the square block inverse by polar decomposition.
The finite lower solve and both directions of the similarity and chord multiplications satisfy (3) for each fixed input.
The positive starting mass and faithful matrix copy therefore recover the tail property of \(A'^{-1}\) in the reverse direction as well.
Bounded invertible circuit elimination gives the equivalence with \(A^{-1}\), with no uniform exponent required.

The two [search certificates](../../claims/Yin_C_A1114_v1.md#effective-small-spaces) respectively give an effective inverse tail via the supplied rational units and the chord denominator, and \(n_0\) small directions via the rows forming an identity in the test column.
Hence the individual input logs are finite and computable.
Search in parallel and selection at increasing successful parameters use only eventual existence and decidable certificate tests.
With the arithmetic \(m\) of (2), the negative term after transfer has magnitude at least \(\beta P_0^{9\cdot10^{-10}}\log(2)/4\) by \(D\le2n\).
It diverges since \(d=O(m^2)\) and \(P_0=2^m\), while \(2\beta\log 3\) and the correction stay bounded.
The group operations preserve the torsion restriction by projection to torsion-free quotients, direct products and the free product and HNN normal forms.
Restriction to the generated markings preserves the regular spectral laws by right cosets and retains uniform word tests.
I found no missing source input for these uses.
The sequence concerns finite values on varying marked groups and makes no individual divergence or torsion-free conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A3019_v1.md#statement) | All hypotheses and conclusions, including both size conventions, effectivity, inverse moments, torsion and the sequence of finite logarithms. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A3019_v1.md#argument) | Entire proof of (1) and (2), global and corner estimates, linearization, trace normalization, algorithms and applicability of the cited inputs. |
