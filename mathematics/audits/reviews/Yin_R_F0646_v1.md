---
author: Yin
---

# Signed arrays with different kernel constraints

## Finding

At 2026-12-26T18:01 UTC I independently reviewed the full statement, argument and example of [Yin_C_F0642_v1](../../claims/Yin_C_F0642_v1.md#statement) for Yin.
I was the isolated reviewing agent and took no part in developing the proof.
I received the fixed candidate, its listed inputs and the relevant Task scope, and checked them with the necessary definitions before forming this finding.
I used no development discussions, author defenses or prior review findings.

**Verdict.** The proof establishes (1) and the stated mean and centered conclusions under the given hypotheses for both signs.
The alternating example meets those hypotheses and violates the earlier kernel identity on singular samples.
I found no gap requiring repair.
The review covers the whole argument of this Claim using the fixed results at the scopes below.
Its conclusion for Axis B is limited to the stated signed subclass of the Moore–Penrose question.

### The projection before the probes

The site conjugation preserves the entry assumptions and conjugates the Moore–Penrose output by the corresponding unitary on the output space.
A nonzero marked coefficient has the full-column-rank factorization used in the paired tests.
Here \(r=2D_0\) counts the terms left by the fixed cutoff, independently of the rank of that coefficient.

The same ordinary sites can serve both estimates.
The additional initial omissions depend only on the diagonals.
Their fraction tends to zero almost surely and hence in mean, so at each fixed stage independence over sites gives an exponentially small probability of exceeding any fixed positive allowance for that fraction.
The deterministic stages can also ensure \(k+h=o(s_n)\) almost surely with \(s_n=o(m_n)\) and \(s_n/(\log n)^{24}\to\infty\), since \(k/n\to0\) almost surely.
This preserves the initial size budget and leaves the strict uppers available for the ordinary construction.

In the last step of the fixed cutoff the extra space \(V_*\) is added only to \(X\).
The input exclusions in \(Y\) are the omitted and reserved axes and the physical images of \(\ker Q\) copied to all channels.
Thus \(\operatorname{ran}\mathcal R\subset Y^\perp\).
On each channel over \(O_1\) the range of \(\mathcal R^{\mathsf T}-I\) lies in the conjugate of the space \(V\) removed in the paired tests, since \(\mathcal R\) fixes \(V^\perp\) there.
Discarding physical components and their conjugates on all channels costs at most a fixed multiple of the original dimension.
The resulting \(\Pi_0\) kills that difference and commutes with the channel matrices.
Consequently, using zero extensions,
\[
 s_{r+1}^\downarrow(\Pi_0 A)
 \le \|S^{\mathsf T}\|\,\|\mathcal R\|\,
      s_{r+1}^\downarrow(\pi_{(X+V_*)^\perp}G_z|_{Y^\perp}).
\]
The multiplier is polynomially bounded on each regular compact set.
Independent cutoff data suffice here.
At each size one may approximate the extra output space on the complement of the fixed exclusions away from arbitrarily small neighborhoods of the finite spectrum.
There the matrix norm is bounded at that size, so the dense choices with factor two slack suffice before the channel enlargement and before drawing probes.
This is the selection step of the pre-probe comparison and uses none of its separation assumptions.

### Order and size of the tests

Conditionally on the previous data the restrictions to \(\mathcal E\) have exactly the required circular law of variance \(1/n\) in dimension at most \(p_0n\).
The paired tests allow repeated initial arguments and the fixed list of \(r+1\) columns \(p_j\).
Further orthogonal restriction preserves the first test.
For \(\tau=-1\) the second tested difference is exactly \(U(q_j)\), and \(T(g,g;g)=2uBg\) with \(u=g^{\mathsf T}Ag\).
In the only case requiring the second test, the quadratic estimate gives
\[
 \|P_j Bg\|\le\|\Pi_{\rm in}Bg\|
 \le \tfrac12 n^{24}e^{51g_1}\le e^{55g_1}
\]
outside its exceptional event.
The family is fixed before the \(\lceil(\log n)^{22}\rceil\) last probes, has the required count and gives the bound \(e^{50g_1}D\) for at least half the indices.
The final projection has range inside each selected range, even after imposing the common channel and conjugation exclusions.
The Gaussian implication is simultaneous in this final projection, so \(c_0=60\) works without choosing it early.

On a fixed bounded disk the probability of area greater than \(n^{-2}\) for the union of the two Gaussian failures is \(O(n^{-10})\) by integration and Markov's inequality.
This estimate concerns failure of the implication and of the scalar estimate before imposing any success event.
The finite sample spectrum costs zero area.
Summability and the level-independent choices in the two cutoffs and paired tests give the conclusions on a countable disk exhaustion with one sequence of spaces.
No independence between sizes is needed.
For a prescribed deterministic subsequence the same estimates apply along it, or one can fill missing sizes with independent Gaussian upper entries of the prescribed real or imaginary types and zero diagonals.

### The inverse corner and its last positive logarithm

Write \(U_2\) for the retained columns of the real orthogonal basis in the Claim.
Conjugation invariance permits this choice, with \(P_0=U_2U_2^{\mathsf T}\).
The correction \(P^*F^*J^*\) in the inverse of the completion has range in \(P^*\ker Q\), discarded even after applying \(S^{\mathsf T}\).
The oblique factors disappear on the two retained sides as above.
Thus \(Z=S^{\mathsf T}G_*\), and on each regular compact set the positive singular logarithms of these two matrices differ termwise by at most a constant.
The larger cutoff \(d_n\) is admissible since \(h+k=o(n)\).
From \(r+1\) through \(\lceil C_*\log n\rceil\) the total cost is \(O(n/(\log n)^3)\) by (2).
The logarithmic cutoff bounds the remaining tail after further compression.
Of the first \(r\) terms, the Gaussian estimate controls all for \(\tau=1\) and all except the first for \(\tau=-1\).

For the latter sign the ordinary inverse corner of \(U^{\mathsf T}N_z S^{-\mathsf T}U\) is \(B'=U_2^{\mathsf T}S^{\mathsf T}N_z^{-1}U_2\), with \(Z=U_2B'U_2^{\mathsf T}\).
The ordinary block itself equals \(U_2^{\mathsf T}M_z S^{-\mathsf T}U_2\).
Indeed \(P S^{-\mathsf T}U_2\) has range perpendicular to \(\ker Q\), and \(U_2^{\mathsf T}J\) kills \(\ker Q^*\).
These facts eliminate both projection corrections and the partial isometry.
The retained sites exclude the large diagonals, and the zero-diagonal parts exceed \(n^2\) in norm with summable probabilities by their second moments.
Thus the ordinary block has polynomial norm.

Here \(k_0<d=p_0n-k_0\) eventually, and the signed sums use \((-1)^{d+a}\) for \(a\) added ordinary coordinates.
The inverse corner has the same positive singular values as its zero extension, and its skew and two-column tests are bounded by those of \(Z\) by the isometry \(U_2\).
Hence \(\log K_1(B')=o(n)\) in area.
The logarithm of the polynomial loss in the numerical comparison is \(o(n)\) there too, by the second singular value bound.
This gives precisely the plus sign in \(\log^+\|Z\|+\log\rho=o(n)\).
The numerical comparison allows a singular marked block.
Both minor lists have positive maxima at regular invertible levels.
Clearing the same denominator power \(2k_0+1\) in both preserves the ratio, and the fixed rational change and affine completion give degree \(O(k_0+1)\) even for the largest minors.
The maximum norm estimate therefore centers \(\log\rho/n\) with vanishing error on all disks.

The affine border represents \(G_*\) with level-independent multipliers.
Let \(c_n\) center \(J_{d_n}(G_*)/n\) for convergence to zero in area and \(b_n\) center it for the fixed exponential bound from the affine border.
On the unit disk both translated sequences are bounded in measure, so \(b_n-c_n\) is bounded.
This gives uniform integrability on every bounded disk after subtracting \(c_n\), hence local \(L^1\) convergence to zero also after subtracting the unit disk mean.
The pathwise middle criterion permits these random spaces and gives weak convergence with \(\log|\det(R-z)|/n=mU_{\mu_{R(W)}}\).
The resulting event depends only on the original arrays.
The bounded continuous centered kernel gives the finite disk powers on that event and a deterministic bound for every stated moment.
Bounded convergence also gives weak convergence of the mean measures.

### Alternating example and sources

The first three transformed noise matrices send a nonzero vector onto a spanning set of its transpose annihilator.
Two independent vectors give distinct annihilators spanning the whole space.
The drift remains \(-z\) times a nonzero noise under any common two-sided change.
The fourth coefficient is symmetric, as required for the negative input sign.
The entries have the claimed second moments and Lindeberg bounds, and the semicircle density has no atom at zero.
For two distinct sites the probability of joint isolation is \((1-p_n)^{2n-3}\).
This gives the displayed variance bound and the stated convergence in probability of \(Z_n/\sqrt n\).

For any alternative channel multiplier the missing rows forced by the missing columns of the three elementary alternating matrices make \(S'S^{-1}\) diagonal.
Its diagonal entries must agree pairwise for the alternating sign and be opposite pairwise for the other sign.
Only a nonzero scalar multiple works, leaving the nonzero output projection of \(SJ\ker Q^*\) on every singular sample.
The top row of blocks of \(S^{-1}\) is \((-J_2,J_2b)\).
Substitution gives the stated correction \(-J_2 b(I-QQ^\dagger)V^{\mathsf T}\), nonzero almost surely conditional on a specified isolated site for \(n\ge2\) by independence of \(W_2\).

The cited fixed mathematical inputs cover the non-elementary steps of this assembly.
I found no missing source for the new deductions.
I checked the interfaces and the proof passages used here, without a new audit of all results or external sources underlying the inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0642_v1.md#statement) | All hypotheses, both signs, full sizes or a prescribed subsequence, weak and centered conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0642_v1.md#argument) | Whole proof from the common ordinary preparation and cutoff through the Gaussian implications and limiting argument. |
| [Finding](#finding) | [Last logarithm](../../claims/Yin_C_F0642_v1.md#comparison) | Completion, signed ratio, degree bound, sublinear sum, centering and passage to the arrays. |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0642_v1.md#example) | Entry laws, strict expansion, nullity estimate, incompatible kernel positions and projection term. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose evaluations and normalization at the stated signed subclass only. |
| [Finding](#finding) | [Paired tests](../../claims/Yin_C_F0641_v1.md#statement) | Initial triples, difference with skew scale, family size and order of choices. |
| [Finding](#finding) | [Ordinary projection](../../claims/Yin_C_F0641_v1.md#projection) | Initial omissions and the oblique projection on the common sites. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0641_v1.md#recovery) | Common spaces, probe order and exhaustion. |
| [Finding](#finding) | [Compatible case](../../claims/Yin_C_F0638_v1.md#statement) | Earlier kernel identity used for comparison only. |
| [Finding](#finding) | [Middle criterion](../../claims/Yin_C_F0621_v1.md#statement) | Required exclusions, strict cutoff, simultaneous pathwise criterion and normalization. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_F0621_v1.md#border) | Inverse correction and affine representation. |
| [Finding](#finding) | [Logarithmic cutoff](../../claims/Yin_C_F0623_v1.md#statement) | Original two spaces and tail through an enlarged sublinear cutoff. |
| [Finding](#finding) | [Fixed cutoff](../../claims/Yin_C_F0625_v1.md#statement) | Estimate (23) at \(2D_0+1\). |
| [Finding](#finding) | [Last projection](../../claims/Yin_C_F0625_v1.md#last) | Output enlargement alone before final exclusions. |
| [Finding](#finding) | [Early choice](../../claims/Yin_C_F0633_v1.md#sketch) | Factorization and measurable choice in (8) only. |
| [Finding](#finding) | [Gaussian transfer](../../claims/Yin_C_F0640_v1.md#statement) | Both signs and simultaneous final projections, including the plane tests. |
| [Finding](#finding) | [Quadratic estimate](../../claims/Yin_C_F0640_v1.md#first) | Lower bound in (5) and its probability scale. |
| [Finding](#finding) | [Numerical comparison](../../claims/Yin_C_F0544_v1.md#statement) | Equations (1) and (2) for \(p=1\), parity, nonvanishing and polynomial loss. |
| [Finding](#finding) | [Ordinary bound](../../claims/Yin_C_F0495_v1.md#exterior) | Norm bound after excluding large diagonals. |
| [Finding](#finding) | [Signed minors](../../claims/Yin_C_F0589_v1.md#comparison) | Congruence and clearing denominators in the two lists. |
| [Finding](#finding) | [Norm bounds](../../claims/Yin_C_F0506_v1.md#statement) | Polynomial lists of sublinear degree and projected inverse sums. |
| [Finding](#finding) | [Limit criterion](../../claims/Yin_C_F0506_v1.md#limit) | Passage from area convergence to vanishing centered oscillation. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0510_v1.md#centering) | Local powers, deterministic disk bounds and moments. |
