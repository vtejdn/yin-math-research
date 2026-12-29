---
author: Yin
---

# Independent review of the determinant formula for two commuting shifts

## Finding

At 2026-12-29T12:02 UTC I independently reviewed for Yin the entire statement and argument of [C2321 v1 at the initial decision](../../claims/Yin_C_A2321_v1.md#decision-initial), dated 2026-12-29T11:59 UTC.
I was the isolated reviewing agent and took no part in proof development.
I read the fixed proposal and then its cited inputs at their points of use, without development discussion, author defenses or prior project review findings.
The proof passes for both infima, the norm closure, the restricted factors and the two-sided order in (4) for the ordered product (3).

**Group and determinant.**
Conjugating the original copy by the two shifts reaches every factor.
Projection to the shift group reduces the torsion question to the direct sum of rows, where each nontrivial finite-order element would have a nontrivial finite-order component in a free product.
Free product normal form excludes this for torsion-free \(G\).
Restriction of the regular representation to a subgroup gives copies of its regular representation on the right cosets, with the original trace at the identity.
The ambient group von Neumann algebra has a faithful normal tracial state, and all commutator entries and inverses are bounded, so the [finite-tracial multiplicativity input](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) gives \(\tau\log|W|=0\).
For \(P,Q\) the upper spectral projections at a common threshold of \(C^2\) and \(u^2|W|^{-2}\), the displayed operator inequality forces \(P\wedge(1-Q)=0\).
Thus \(QP\) has initial support \(P\) and final support at most \(Q\), giving the trace comparison.
The floor \(e^{-T}\) is inactive on \(u|W|^{-1}\) by the second norm, so integrating the truncated logarithm gives exactly \(d_T\le u\).

**Ordered words.**
Centering removes the block between words that do not start in the given factor.
Unique reduction gives the creation bound \(b\) even for infinite coefficient vectors, and traciality gives the same bound for annihilation by adjunction.
Adjacent distinct indices force the stated order of the blocks.
For fixed outer lengths \(p,q\), different factor lists of the same length have orthogonal prefix spaces on their respective sides, reversing the input list for annihilation.
A pair of lists specifies at most one decreasing word without a middle letter.
With a middle letter, the allowed diagonal blocks have mutually orthogonal domains and ranges, so summing over that letter costs at most \(a\).
This validates the two Cauchy–Schwarz bounds, including an empty outer list, and the sum of the \(k+1\) and \(k\) splits at degree \(k\) gives (5).

**Number of roots.**
For \(x\mapsto e^{-x/n}\), the extreme derivative magnitudes on the spectral interval are the extreme root values divided by \(n\).
Dividing by \(m\) and taking the variance by independent differences gives (6) in both directions.
Centering \(L_T-I_T\) eliminates the linear term in (7).
At the stated sufficient \(n\), the logarithm of the upper bound for one plus the error is at most
\[
   \epsilon^2/10^4+2\epsilon/10^4+0.04\epsilon/0.99
   <0.041\epsilon,
\]
which leaves the claimed strict margin.
Conversely, compression to one factor retains exactly the scalar and its own centered letter, so the positive compression has extreme ratio \(e^{\omega/n}\le(1+\epsilon)/(1-\epsilon)\le3\).
The logarithm of the middle ratio is at most \(3\epsilon\) on this range.
Orthogonality of the one-letter terms to all other lengths gives \(\epsilon\ge(m^n/d_T)\sqrt n\,b\ge\sigma/(3\sqrt n)\).
Together with \(n\ge1\) these give (4), also when \(C_T\) is scalar.

**Commutators and limits.**
The order \(U_k=Z_{k-1}F_0^k\) yields \([g,U_k]Z_{k-1}=Z_k\) without permuting letters within a row.
Commutation of the shifts transports the first commutator unchanged to each row.
In rows \(1\le j<n\) the shifted inverse from the second commutator is precisely the rightmost \(Z_{n-j}^{-1}\) in row coordinates.
The last row contributes \(Z_0^{-1}=1\), leaving \(Z_n\) in row zero, also for \(n=1\).
The contraction and inverse bounds give \(e^T\) per row in either direction.
Since \(T>0\), the bound \(e^{nT}\) leaves room for norm approximation of both factors and their inverses under the bound \(e^{2nT}\).
Bernstein polynomials with positive rational coefficients in the Bernstein basis approximate the two continuous functions separately.
Substitution preserves the stated grid since the last entry of \(B\) is empty, and conjugation by group elements and rational polynomial operations preserve the asserted ring memberships of \(A,B\).
At fixed \(T\), right multiplication by \(C_T^{-1}\) transfers norm convergence to the required closure.
Both terms of the maximum at this limit are bounded by \(d_T\).
Sending \(T\) to infinity for fixed \(W\) in the lower bound and using the first infimum for each \(T\) in the upper bound allows infinite logarithmic loss.
The right derivative of the integrated loss counts precisely \([0,e^{-T})\), whose mass decreases to that of the kernel.

**Source scope.**
I checked the bounded-invertible use against the retained FK52 source unit and the first-syllable decomposition against [Ricard and Xu, Fact 2.6, pp. 7–8](../../literature/pdf/RX06--arxiv-v2.pdf#page=7).
The cited [alternating product](../../claims/Yin_C_A1708_v1.md#operator-bounds-for-bounded-letters) and [cyclic collection](../../claims/Yin_C_A2320_v1.md#collecting-commutators-on-different-factors) passages match the comparisons.
The decreasing-list estimate and the two commuting shifts are justified locally.
I found no missing substantive source input at these interfaces.
This review covers neither a fresh audit of the original source proofs nor the full comparison Claims or Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2321_v1.md#statement) | All hypotheses and conclusions, including the cost and restrictions for the ordered product. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2321_v1.md#argument) | Entire proof through the two infima and recovery of the spectral masses, including the declared input interfaces. |
| [Finding](#finding) | [FK52 source unit](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Applicability of multiplicativity to bounded invertibles in the ambient finite tracial algebra. |
