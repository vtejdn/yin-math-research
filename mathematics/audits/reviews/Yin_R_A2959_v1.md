---
author: Yin
---

# Independent review of the sharp tensor volume error in C2968 v1

## Finding

At 2027-01-01T22:05 UTC I found the full statement of [C2968 v1](../../claims/Yin_C_A2968_v1.md#statement) supported by its [argument](../../claims/Yin_C_A2968_v1.md#argument).
I was an isolated reviewing agent for Yin and took no part in developing the proof.
I received the fixed claim, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs cited below, without the development discussion, assessments or earlier review conclusions.
I checked the cited results as inputs at the indicated interfaces.
I did not re-audit the complete upstream proofs or their original literature.
This comparison does not decide the determinant bounds in A0006.

### Upper bound and admissible sequences

With the [regular volumes of C2951](../../claims/Yin_C_A2951_v1.md#comparing-the-volumes) and [averages of C2966](../../claims/Yin_C_A2966_v1.md#the-two-differences), the trace divisor on the regular side is \(2m\) throughout.
For each fixed allowed scale \(c\), the regularizing term has norm at most \((1-l/c^2)^{2n}\) when \(X\ge lI>0\).
Thus the spectral ratio for \(K_n\) is at most \(h/l+o(1)\).
Both \(P_r\) and \((1+P_r)/(1+\beta_q P_r)\) are nondecreasing for \(r\ge1\).
For \(q\ne1\), [C2967 (1)–(3)](../../claims/Yin_C_A2967_v1.md#a-bound-for-the-difference-after-subtraction) allows the target \(\min(G_n,B_n(\beta_q))\) at each \(n\), with \(N\ge n\) and errors tending to zero.
Its dyadic construction gives exact transport, identity columns and vanishing index difference, so this upper bound applies to each of the three infima.
For \(q=1\), the [opposite-order estimate](../../claims/Yin_C_A2967_v1.md#an-upper-bound-from-opposite-spectral-orders) uses only the regular spectral law and its unitary conjugate.
It gives \(0\le G_n\le \log(1+P_{h/l+o(1)})/4\) independently of the table.
With sufficiently many copies the trivial assignment and \(W_s=s^{-1}W\) for the identity word give identical compressions and zero index difference.

### Bound for every comparison at finite order

For fixed \(U\), varying one eigenvalue \(x=e^t\) gives second derivatives \(\lambda(1-\lambda)e^t/(1-\lambda+\lambda e^t)^2\ge0\) in the averaged log determinant after the indicated congruence.
The subtracted term is affine in \(t\), so endpoint choices suffice in the same basis.
Taking complements exchanges the two scalar values and preserves \(P_{h/l}\).
For \(k=aD\le D/2\), the Gram matrix of the two isometries contributes the \(k\) pairs \(1\pm\sqrt{\lambda_i}\), including the zero eigenvalues when the ranges intersect.
Padding by \(D-2k\) zeros gives the correct multiplicity even for coincident ranges.
Dividing each determinant pair by \(hl\) gives (3) with divisor \(2D\).

The least possible real part of a ratio of two \(q\)-th roots is \(1-2\beta_q\), including \(q=1\).
Applying the resulting bound to \(P-aI\) gives \(\tau(PQ)-a^2\ge(1-2\beta_q)a(1-a)\).
Since \(\sum_i\lambda_i=D\tau(PQ)\), Jensen's inequality gives the stated estimate for \(a>0\).
For \(b=2\beta_q P_{h/l}\) the derivative of \(a\log(1+b(1-a))\) is at least \(b(1-2a)/(1+b(1-a))\).
The endpoint \(a=1/2\) gives (2), and zero rank or equal scalar values give zero gain.

By the [definition of order](../../claims/Yin_C_A2966_v1.md#a-finite-table-and-the-order-seen-by-ordinary-matrices), nearest-root rounding has normalized error at most \(\pi\|L^q-I\|_{2,D}/(2q)=o(1)\).
Complexification preserves the volumes.
Expanding the two compressions using the isometries \(sW_s,WU\) gives the claimed \(2R\) estimate.
The change in averaged volume is at most \(\|B-U^*AU\|_{2,D}/(4l)\) by the trace derivative.
Keeping \(A^{\otimes N}/2\) in the [constant paths](../../claims/Yin_C_A2966_v1.md#what-the-constant-paths-remove) costs at most \((\log 2)/(2N)\) per factor.
This proves (4) for all allowed sequences without any relation between rates.

### Sharpness and the order of the limits

The two cosets are distinct and interchanged by \(s\) and \(s^{-1}\).
Their lamps generate a copy of \(\mathbb Z^2\), whose nonconstant character monomials have zero group trace.
This gives product Haar measure directly, in the [Fourier representation used in C552](../../claims/Yin_C_A0552_v1.md#intersections-and-countable-groups), without requiring its filtration hypotheses.
The transitive action and the torsion-free kernel give the asserted generation and torsion properties.
The equality of the two real parts is a null event by conditioning on one circle, and interchange gives equal mass on the two sides.
The factor \(8^j\) clears every denominator in (5), and the bounds \(8^ja\le Y_j\le8^jb\) imply invertibility, the ratio constraint and a join bounded below by \(2(8^ja)^2I\).

For finite \(q\) and each fixed \(j\), (4) gives every admissible sequence the lower bound
\[
 \liminf |d_{n,N}|\ \ge\ \lim_n G_n(Y_j)-\tfrac14\log(1+\beta_q P_{r_0}).
\]
The right side survives the infimum.
Only then does \(j\) tend to infinity in the lower bound for the supremum.
The Bernoulli variance estimate and bounded convergence after rescaling give opposite values \(a^2,b^2\) on the two halves, so the limiting regular gain is \(\frac12\log((a^2+b^2)/(2ab))\).
Rational approximation from below includes equality at \(r=1\).
This proves the lower bound even for real assignments and the lower limit, while the upper bound already handles the upper limit and the most restrictive sequences.
For infinite order nonnegativity suffices.
Sending \(r\) to infinity gives the three unrestricted values, since C2967 (2) also covers singular inputs for \(q\ne1\).
Unbounded error for \(q=1\) uses varying inputs and implies no individual divergence.

### Realization of orders

The [group](../../claims/Yin_C_A2964_v1.md#a-single-presentation) and [finite subset tests](../../claims/Yin_C_A2964_v1.md#uniform-tests-with-words-of-unbounded-length) of C2964 apply to a singleton of infinite order and to real orthogonal assignments.
Both cyclic edge maps are injective, so the [amalgam argument](../../claims/Yin_C_A2964_v1.md#combining-two-infinite-order-elements) embeds the vertices and confines finite-order elements up to conjugacy to them.
One identifying relation suffices.
The successive products cost at most \((q_0-1)\epsilon\) in comparing \(L^{q_0}\) with the assigned \(a\), also for \(q_0=1\).
The cyclic quotient gives a constant sequence of exact assignments with each nonmultiple power at normalized distance \(\sqrt2\) from the identity.
An irrational rotation on the infinite cyclic group excludes every positive power.
Finally \(q_0=3\) realizes the least \(\beta_q=3/4\) among \(q\ne1\), proving the last sharpness assertion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2968 v1 statement](../../claims/Yin_C_A2968_v1.md#statement) | All ratios and orders, sequence classes, limit variants, scalar and unrestricted suprema, and realization of orders. |
| [Finding](#finding) | [C2968 v1 argument](../../claims/Yin_C_A2968_v1.md#argument) | Entire proof including the projection bound, approximate transport, scalar examples, order construction and applicability of the cited inputs. |
