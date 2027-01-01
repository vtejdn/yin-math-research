---
author: Yin
---

# Independent review of recovery and entropy in C2861

## Finding

At 2027-01-01T00:59 UTC I found the full statement of [C2861 v1](../../claims/Yin_C_A2861_v1.md#statement) supported by its [argument](../../claims/Yin_C_A2861_v1.md#argument) with the inputs specified below.
I reviewed it as a separate agent outside proof development, with the fixed mathematical text, selected dependency passages, the external theorem and the original Task contract.
I consulted no earlier findings or development discussion.
This is a review of the Claim alone.
The comparison group illustrates the limitation of a finite entropy bound and supplies neither a Schur realization of the targets nor a resolution of the [determinant questions](../../tasks/Yin_T_A0006_v2.md#contract).

### Recovery from the integer rows

For a coordinate function \(X_g\), the two successive substitutions \(\rho(a)\rho(b)\) give \(X_{gb^{-1}a^{-1}}\), and \(z_{a^{-1}}=\rho(a)z_1\) for the right-translated field.
This gives the required left convolution at the identity.
The polar isometry of the injective square \(D\) has initial projection \(I\) and final projection of the same finite faithful trace, so no row vanishes.
The integer \(w_i\) lies between the negative and positive coefficient sums of its row, with at least one endpoint excluded.
This proves the product bound \(J_D\) before auxiliary data.

The stabilizer of each nonconstant product basis vector acts freely on its finite nonempty support and is finite.
For a stabilizer \(H\), the orbit basis at \(aH\) maps equivariantly to \(|H|^{-1/2}\mathbf 1_{aH}\) in the left regular representation.
Thus the centered operator \(T\) is injective even when intermediate observations have dependent translates.
On the centered \(z\) the multiplier in (2) is \(u/(u+\delta)\) for \(u\) in the spectrum of \(T^*T\).
It is bounded by one and the zero spectral projection vanishes.
Polynomial approximation at fixed \(\delta\) therefore gives recovery in the closed linear span of centered \(w\)-coordinates.
The \(L^2\) space of their completed sigma field is closed, and countability gives simultaneous measurable recovery at all sites after restoring the means.
Both \(A f\) and \(B\lfloor Y f\rfloor\) are integral, giving the negative sign in (3).

### Finite classes and entropy

The convolution modulo one acts separately on right cosets \(Kg\).
A change inside a class \(V\) affects only \(LV\), whose input coordinates lie in \(L^{-1}LV\).
Consequently a second filling with the same boundary and outputs would violate finite-difference uniqueness after identical extension.
The priorities from C2859 can use \(FT\) as the finite set of sites requiring independence, since the mark offsets may be chosen anywhere in infinite \(G\), even for finite \(K\).
The symmetric difference of \(Fg\) and \(Fag\) has size at most \(\delta |F|\), and their union has size at least \(|F|\).
A unique minimum there is uniform in position, so including ties gives the stated \(2\delta\) bound.
Every exterior site \(av\) with \(v\in V\) and \(a\in T\) sees \(v\) via \(a^{-1}\in T\) and is flagged.
The marks identify a class by checking the finitely many candidates in \(F^{-1}c\) for its center \(c\).

At flag probability \(p\le 2|T|\delta\) the extra boundary cost is at most \(H_2(p)+p\log_2 N\), with \(H_2\) binary entropy.
The mark entropy can be made arbitrarily small separately.
A finite predictor for the resulting generator has an error correction of the same form at its own error probability, since the encoder also computes the predictor.
This gives exact local decoding on the support, restricting the base to its positive masses and treating a point mass separately.

I checked the definition of the supremum and Theorem 6.6 in Seward, arXiv:1501.03367v4, [p. 24](../../literature/pdf/Sew19--arxiv-v4.pdf#page=24) and [p. 26](../../literature/pdf/Sew19--arxiv-v4.pdf#page=26).
I accept this external theorem at statement level without auditing its proof.
For each countable overgroup the same windows work on right cosets of \(G\), and inversion of indices identifies the right shift convention with the usual left shift.
The base is finite and the group countably infinite.
In bits the minimum of \(\log_2 N\) and the supremum of **finite** free ergodic Rokhlin entropies is at most \(\log_2 J_D\) after taking the infimum.
The strict inequality \(N>J_D\) forces the bound on that supremum.
The formula for another finite base and the equality of infima in C2859 then give the claimed local codes with arbitrary positive slack.

### Affine targets and repeated encoding

The affine subgroup is amenable as an extension of abelian groups.
In the scalar case multiplication by \(2^R\) converts the residue information to the recurrence modulo \(2^R\) on the translates of \(t^m f\).
Both end coefficients are units, so \(2M-1\) consecutive values determine an entire orbit in both directions.
A finite difference has such a zero interval on each infinite orbit, and \(t^m\) permutes the sites.

For the matrix, the transformed block in C2853 gives
\[
  2^{-r}\big((H_0+H_1)t^{-1}-H_0-H_1 t^{-1}xt\big).
\]
The two nonidentity labels lower the height or add \(1/2\) at fixed height.
Their inverse translates at the first disagreement thus read earlier sites.
The cokernel of \(H_0=H\) modulo \(2^r\) is \(\mathbb Z^\ell/(H\mathbb Z^\ell+2^r\mathbb Z^\ell)\).
Its order is a power of two dividing \(|\det H|\), proving the lower bound on the number of distinct images and hence on the alphabet of representatives.
Here \(2k-\lceil 2m/3\rceil=\lfloor(2k-2)/3\rfloor\ge\lfloor m/32\rfloor\) for \(k\ge1\), including equality at \(k=1\).
Thus \(r\ge M>2k=v_2(M)\), and the entry \(M\) guarantees at least two images.
The determinant estimate from C2853 and \(r=M+O(k)\) give \(J\sim hM/2\).

Since \(\lceil\log_2 J_D\rceil\le R-1\) under the stronger scalar hypothesis, only finitely many replacements and one padded final encoding are needed.
Each packet stores the initial blocks of the shifted fields for every stage.
The distinct first and repeated letters force disjoint packet intervals, and independence on disjoint test intervals gives marks in both directions almost surely on every orbit.
With fixed packet length \(b\), the nonzero probability is at most \((b+1)\alpha\beta^l\) for the two positive letter probabilities \(\alpha,\beta\).
The ternary entropy tends to zero.
Reversing the encodings uses the original Bernoulli representation at each stage.
The \(3J_D\) symbol bound applies to recovery modulo null sets before a possible exact correction.

### Comparison and source scope

C2484 at \(p=2\), \(m=1\) allows \(b<n\) for sufficiently large \(q\).
The affine group has the finite presentation with \(txt^{-1}=x^2\), since the ascending union of the cyclic subgroups generated by \(t^{-j}xt^j\), \(j\ge0\), gives the dyadic translations.
The direct product in C2861 is therefore finitely presented and torsion-free.
C2590 preserves finite presentability, puts every finite subgroup into a conjugate of the product and excludes nontrivial sofic images.
The embedded relation yields the differences \(f_g-f_{\zeta^{-1}g}\) over \(\mathbb F_2\), requiring only infinite order of \(\zeta\) in the overgroup.
The order-one packet argument works for each successive \(n\)-to-\(b\) replacement, giving \(3\cdot 2^b\) symbols and at most \(b+\epsilon\) bits before exact correction.

I found the source identifications sufficient for these uses.
I took the selected block formula and determinant estimate of C2853 and the group and matrix existence statements of C2484 and C2590 as inputs.
I checked the priority and correction arguments of C2859 at the uses above.
This finding does not re-audit the upstream constructions or any other parts of those Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2861 statement](../../claims/Yin_C_A2861_v1.md#statement) | All hypotheses and conclusions, including the distinct entropy, alphabet and recovery guarantees. |
| [Finding](#finding) | [C2861 argument](../../claims/Yin_C_A2861_v1.md#argument) | Entire proof, including both affine targets, transfer to overgroups and the comparison construction. |
| [Finding](#finding) | [C2853 statement](../../claims/Yin_C_A2853_v1.md#statement) | Affine data and parameters for the scalar and normalized targets. |
| [Finding](#finding) | [C2853 binomial minor](../../claims/Yin_C_A2853_v1.md#the-binomial-minor-in-the-normalized-system) | Formula (3), nonsingularity and valuation estimate as inputs. |
| [Finding](#finding) | [C2859 statement](../../claims/Yin_C_A2859_v1.md#statement) | Observation convention and equality of entropy infima. |
| [Finding](#finding) | [C2859 finite priorities](../../claims/Yin_C_A2859_v1.md#finite-priorities-and-rare-marks) | Local independence and arbitrarily small mark entropy. |
| [Finding](#finding) | [C2859 exact recovery](../../claims/Yin_C_A2859_v1.md#exact-recovery) | Finite predictors, support, correction and passage to the infimum. |
| [Finding](#finding) | [C2484 statement](../../claims/Yin_C_A2484_v1.md#statement) | Equations (1) and (2) at prime two and precision one. |
| [Finding](#finding) | [C2590 embedding](../../claims/Yin_C_A2590_v1.md#embedding) | Embedding, finite subgroups, finite presentation and sofic images. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only, without a completion review. |
