---
author: Yin
---
# Diagonal balancing and the sharp bound on common coordinates

## Finding

At 2026-12-24T04:05 UTC I independently checked the full [proposal through its initial decision](../../claims/Yin_C_A1569_v1.md#decision-initial) in an isolated agent context for Yin.
I had no role in developing the argument.
I examined the statement, proof and equality example before checking the two standard source statements below.
I received no proposer discussion, defense or earlier review.
The links to the Tasks, strategies and C1371 give provenance only.
This finding covers the Claim alone.

**The equivalence (1)–(2), positivity of the changes, inequality (3) and its asserted sharpness all pass.**
I found no missing mathematical premise.

### Coordinate ranks

The compression of \([WP]\) to \(S\) has support \([W_S\pi_S P]\) of trace \(r_S\) by invertibility and polar decomposition.
Trace continuity in \(L^2\) gives the restrictions in (2), including equality for the full set.
On \(\operatorname{im}P\) the kernel of restriction to \(S\) has dimension \(p-r_S\).
Restricting coordinate \(i\) to this kernel gives rank \(r_{S\cup\{i\}}-r_S\) by the same dimension identity.
This proves diminishing increments even for nonclosed images.
Integrality and the one-coordinate bound make each increment zero or one.
Each retained coordinate still increases rank after skipped coordinates are removed, so the chosen basis saturates every prefix.
The consecutive differences of the ordered weights are nonnegative, and the final weight multiplies the common total \(p\).
Thus separation works even for negative weights.
When \(p=0\), faithfulness gives \(P=0\) and (2) forces \(c=0\).

### Lower bound and descent

For a basis \(I\) the two support projections of \(C\) have full trace in their respective corners of size \(p\).
Faithfulness gives an injective map with dense range, so the polar part of \(BC\) transfers the regularized logarithm between these corners without changing its summed trace.
The two copies of \(PW^*WP\) dominate \(C^*B^2C\) and \(e^{-2T}I_P\) separately.
Since \(B^{-2}\ge e^{-2T}I\), the stated comparison follows.
The local trace derivative follows by differentiating a norm-convergent logarithm series with ratio strictly below one.
It gives monotonicity on increasing line segments and cancels both copies of \(\mathrm t\log B\) in the congruence calculation.
For \(0\le x\le1\) and \(T\ge1\),
\[
   -4\le T^{-1}\log(x+e^{-4T})\le T^{-1}\log 2.
\]
The integrand tends to zero for every \(x>0\), and the spectral measure of \(CC^*\) gives zero mass to \(x=0\).
Finitely many bases and affinity in \(c\) give uniformity in (4) without integrability of \(\log(CC^*)\).

Differentiating the inverse in the range projection gives the two off-diagonal terms displayed in the proposal.
Consequently \(F'(0)=-\mathrm t(H^2)\) for the chosen step and \(F''(t)=2\|(1-R(t))HR(t)\|_2^2\le2\mathrm t(H^2)\).
Integration to \(1/2\) gives the claimed decrease.
Both the product and its inverse have norm at most \(e^{m/2}\) since \(0\le c_i,R_{ii}\le1\).
Starting at \(F(1)=0\), (4) now bounds the sum of the first \(m\) squared errors by \(o(m)\).
The resulting subsequence controls all coordinates at once, and diagonal unitary conjugation preserves the errors from scalars.

### Intersection and equality

For \(T\subseteq S\), restricting the closed image defining \(P_S\) again and taking closure gives rank \(r_T\) by continuity.
Thus maximality supplies every subset inequality and equality on \(S\), with positive denominator whenever some \(a_i>0\) on the set.
If all \(a_i\) vanish the estimate is immediate.
Since each \(u_i\) normalizes \(M\), the diagonal \(D_S^*WD_S\) is invertible over \(M\).
In particular \(\mathrm t(V)=\mathrm t(Q_S)\le\mathrm t(Q)\).
The common image projection \(E=[W\pi_SK]\) has trace at least \(a_*\) and satisfies \(E\le R D_S V D_S^*R\) by the two inclusions.
Every off-diagonal trace term vanishes by the stated orthogonality.
The error in the remaining sum is bounded by \(\sum_{i\in S}\|R_{ii}-c_iI\|_2\), independently of the varying \(V\).
This yields \(L\le\mathrm t(Q)\), and comparing with the full positive support gives (3) since its rank is at most \(p\).
No integrality of \(Q\) or \(K\) entered.

The row and column spaces have dimensions \(p,q\).
The exponents \(qi-j\) run once through \(0,\ldots,pq-1\), giving orthogonality for the group trace.
The proposed common column has a unitary in every coordinate, so its range projection qualifies as \(K\) and the left side is \(pq\), also for \(p=1\) or \(q=1\).

### Source and wording checks

The proposal proves two established steps locally but omits their attribution.
The rank calculation verifies the matroid hypotheses of [Edmonds, *Matroids and the greedy algorithm* (1971), p. 132, (39)–(44)](https://doi.org/10.1007/BF01584082), whose basis polytope is exactly (2).
The volume identity is the bounded invertible case of [Haagerup and Schultz, arXiv:math/0605251v1, Definition 2.1 and Proposition 2.5](https://arxiv.org/pdf/math/0605251v1).
Bounded invertibles have finite trace logarithms, and multiplying the normalized log determinant by the trace of the unit gives the summed convention here.
I checked these statements and their applicability for attribution only, without auditing their source proofs.
The determinant is multiplicative and its logarithm is additive.
In the opening summary, the coordinate restriction may have only a densely defined inverse.
A bounded inverse would force a finite trace logarithm of its modulus.
The stated \(L^2\) convergence also gives the summary's trace norm convergence by Cauchy–Schwarz.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1569_v1.md#statement) | All hypotheses, (1)–(2) including positive diagonal changes, (3) and sharpness for every positive integer pair. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1569_v1.md#argument) | Necessity, coordinate bases, uniform sublinear lower bound, descent, restriction and trace comparison, and the bilateral shift equality example. |
