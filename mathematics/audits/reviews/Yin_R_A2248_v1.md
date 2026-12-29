---
author: Yin
---

# Scaling, diagonal products and cyclic double coset lengths

## Finding

At 2026-12-29T07:12 UTC I independently checked the full statement and argument of [C2281](../../claims/Yin_C_A2281_v1.md#statement) for Yin through the initial decision of 2026-12-29T07:08 UTC, Git blob `f2346d268ebd5b16705e29acec013f2f4342c5b3`.
I was a separate agent outside proof development and received the fixed proposal and its named inputs for an initial review, without proposer discussion, defenses or prior findings on the proposal.
I find the recurrence (5) valid without (2) and the exclusion (4) proved under (2), including the stated repeated-root cases.

I checked the reductions in both coset directions.
Right division conjugates the pair and preserves the regular fractions on \(H\).
Off \(H\) the infinite right orbits on \(H\backslash G\) preserve absence of a pole under division, while on \(H\) a lost order is matched by the shortened denominator.
Full orders persist by the left divisibility test.
The ordinary case allows the same generator twice.
The separated product congruences lift scaling by cancellation of each principal part and faithfulness on the remaining group ring.
At shared roots they give the two ratios \(k,\lambda^{-1}k\), and at exclusive roots they force both divisibilities of the opposite numerator.
Only the terms on \(H\) need a single factor in the decomposition preceding (6), yielding exactly the regular terms in (7).

I verified (8) in the formal ring before taking the quotient of sequences.
The distinct values \(\lambda^{-n}\) justify the field action modulo eventual equality.
Both determinant arguments use vectors annihilated on both sides by \(a\).
After \(uIw=uJw=0\), the equalities \(Ir=pJ=0\) give \(uI=Jw=0\) by \(w\mid1-r\) and \(u\mid1-p\).
The remaining annihilators have \(\gcd(a,wk,r)=u\) and \(\gcd(a,fu,p)=w\), also for empty pole sets.
For \(uDw\) the error terms vanish by \(fuJ=Jw=0\).
In the comparison of \(pDp\), a nonzero residue on either side makes the difference \(q(x)-zq(y)\) invertible over the rational function field in that local factor.
Two zero residues give zero on the whole primary factors by the imposed order of vanishing.
The comparison of \(rDr\) works with the roles reversed.
Thus \(D=(1-p)D(1-r)=0\) in the quotient, which gives one finite set of translates for all sufficiently large indices.

The tensor map into the formal ring respects balancing and both inverse relations.
Uniqueness of division by \(1-t\) makes evaluation at \(1\) its inverse.
In the successive quotients the \(K\)-orbits over \(G/H\) are free except at \(H\), where \(K\) fixes every fiber label.
This yields (9) including identity interior labels.
Malnormality also gives uniqueness of the two exponents off \(H\) in (1).
At length bound \(L\) the two moved exponents together cost at most \(\rho(2L)\), and a correction for either sign of \(b\) has \(|b|\) terms and one fewer inverse.
With \(j\) inverses at most \(j+1\) positions are processed before a restart or termination.
Hence the depth is bounded by \(\sum_{j=1}^{J_0}(j+1)\), sufficient for both estimates in (10).

The recurrence bounds support by translations of linear length before normalization.
The two orders have identical support, and zero coordinates remain zero on the chosen branches by the original product identities.
Using (11) gives a bound on each column sum there, so iteration costs at most \(O(n)+nc_2\log\rho^{\circ c_2}(n+1)=o(n^2)\) in logarithmic size along one subsequence from (2).
The \(2n+1\) original factors give the common clearing power and linear degree bound independently of poles of the recurrence coefficients.
A nonzero coordinate exists by the affiliated image.
The degree comparison excludes transcendental multipliers, and the bounded change of basis and Cauchy estimates preserve the subquadratic logarithmic bound at every embedding in the algebraic case.
The two integral norms then contradict the ratio \(\lambda^{n^2}\) in either direction off the unit circle.
Failure of (2) gives an eventual exponential lower bound for some fixed iterate by nonnegativity.
This review uses the dependencies at the scopes below and leaves the general determinant questions open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2281_v1.md#statement) | Both conclusions, quantifiers, squarefree reduction and repeated-root conditions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2281_v1.md#argument) | Whole proof from cancellation through (5), the integral basis, (10) and the arithmetic comparison in both orders. |
| [Finding](#finding) | [C2255](../../claims/Yin_C_A2255_v1.md#decision-reviewed-malnormal-scaling) | Applicability to the two ordinary members after cancellation. |
| [Finding](#finding) | [C2262](../../claims/Yin_C_A2262_v1.md#decision-reviewed-equal-cyclic-poles) | Separated congruences and formal lift, integral inverse module and successive bases, clearing and specialization of multiplication matrices. |
| [Finding](#finding) | [C2278](../../claims/Yin_C_A2278_v1.md#decision-reviewed-vanishing-regular-values) | Cancellation, shared ratios and diagonal identities with the regular terms retained and no restriction on conjugate moduli. |
