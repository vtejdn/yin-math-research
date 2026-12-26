---
author: Yin
---
# Independent review of concentration and logarithmic loss after deletion

## Finding

At 2026-12-26T03:48 UTC I checked the full statement and argument of [C1901 v1 at its initial decision](../../claims/Yin_C_A1901_v1.md#decision-initial) dated 2026-12-26T03:46 UTC.
I was a separate agent outside proof development.
I formed my mathematical findings from the fixed proof, the relevant [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematics of C1414 before checking the latter's selected decision and review.
I received no development discussion, defense or previous verdict on C1901.

The proof establishes (1)–(4), including the zero threshold in (1), and the sufficient condition in the argument.
The concentration conclusion is necessary for lack of a common bound at fixed retention.
The phrase “the smaller fraction” after (4) in the inspected text is imprecise.
The replacement \(q e^{-2/B}/8\) exceeds \(q/12\) when \(B>2/\log(3/2)\).
The proof gives (4) with the square root of the corresponding fraction in either case, independently of their ordering.

### Coupling and projection estimates

For fixed \(0<z<1\), the map \(h(y)=zy+(1-z)y^2\) is strictly increasing on \([0,1]\) with \(h(p)<p<h(1)\).
The copy or resample coupling has this intersection probability at each site and is independent across sites.
Multiplication by the retained projection removes the omitted sites from the full-space spectral calculus even at zero.
Bounded continuous ramps converging to the closed spectral cutoff give measurable covariant fields, also for infinite propagation.
Right translation exchanges input and output roots in the expected diagonal sum, with absolute convergence by the row and column norm bounds.
This gives the finite trace used in (5) and in polar decomposition.

On \(J\), the spectral mass above \(t^2\) in each larger corner is at most \(1/16\) on unit vectors for \(t>0\).
For \(t=0\) the kernel inclusions are exact.
Thus \(\|FF'w\|\ge\|w\|/2\) on \(J\), giving \(JF'FF'J\ge J/4\).
Taking traces and dropping the compression proves (5).
The strict spectral complement of \(E_t\) intersects the range of \(F\) trivially, so the polar part of \(E_tF\) has initial projection \(F\) and final projection dominated by \(E_t\).
This yields \(a_y(t)\le a_1(t)\) without assuming a spectral gap.

The Bernoulli products span the cylinder functions.
The two marginal expansions converge in the joint \(L^2\) space, where the cross terms vanish except on equal sets, with factor \(z^{|S|}\).
Applying the bounded operator \(X\) before Parseval gives the stated energy sum.
For \(j\notin S\), the \(j\)-th row of \(F\) vanishes on a zero bit, so adjoining \(j\) multiplies the coefficient at \(j\) by \(\sqrt{\delta/y}\).
Reindexing the nonnegative sums by removing \(j\) from a set containing it gives (6), including \(\mathcal B(1)=\delta a_y(t)\).

On small sets the two orthogonal components of each coefficient contribute at most \(2\theta\|f\|^2+2s^{-2}\|Xf\|^2\) after restriction.
The large sets contribute at most \(z^m\mathcal B(1)\).
At zero every coefficient belongs to the kernel by the energy sum.
In (7) the first term of the left coefficient is at least \(z\delta\), and \(q=\delta(1+(1-z)y)\).
For \(z=1/2\) this gives \(2\theta\le q/6\le\delta/4\) and \(2/\delta\le3/q\), yielding (1) by (5).
For general \(z\), \(2\theta\le zq/4\le z\delta/2\) gives (8).
For (2), retaining \(S\) has probability \(p^{|S|}\) and forces spectral mass at least \(3/4\) below or at \(2t\).
The finite compression trace dominates this Rayleigh quotient, and its expectation is at most \(|S|a_p(2t)\).
The same diagonal bound for \(E_s\) gives \(\theta_m(s)\le(m-1)a_1(s)\).

### Integration and integer columns

On every retained domain the compressed Gram operator has trivial kernel because its quadratic form at \(w\) equals \(\|Xw\|^2\).
For squared singular value \(u\in(0,1]\), the length of the set of \(v\ge0\) with \(u\le e^{-2v}\) is \(-(\log u)/2\).
Tonelli gives the asserted extended loss.
Failure of (3) beyond one common cutoff bounds the tail at \(2\gamma v+\log4\) by a constant times \(n(v^{-B\log2}+e^{-2\gamma v}/q)\).
The Jacobian is constant, and bounded \(n\) controls the initial interval.
The power is integrable for \(B\log2>1\), while (8) gives \(v^{-2}\) with \(z=e^{-2/B}\) for every \(B>0\).
Strict excess over the concentration threshold gives an actual unit vector in the low spectral space, with the member of the family allowed to depend on \(v\).

For \(k=|S|\ge1\), the product of the \(k\) singular values of the selected columns of \(T\) is the square root of a positive integral Gram determinant.
The other \(k-1\) singular values are at most \(R\), giving the lower bound \(R^{-k}\) after division by \(R\).
The triangle inequality and strict concentration prove (4).
Since \(k<B\log v\), a common upper bound on \(R\) gives the claimed polynomial lower bound for large \(v\).

For the sufficient condition set \(d=q/(24C)\).
With \(m=\lfloor e^{d/a}\rfloor\) and \(a>0\) sufficiently small, \(Ca\log(2m)\le q/24+Ca\log2\le q/12\) and \(m\log2\ge e^{d/(2a)}\).
Monotonicity gives \(a_1(e^{-2v})\le a\), also handling \(a=0\).
The stated little-oh rate makes the double exponential term at most \(v^{-2}\) eventually, uniformly under the specified common bounds.

### Dependency and limits

On the injective group-ring tests of [C1414](../../claims/Yin_C_A1414_v1.md#distances), its \(a_q(2v)\) is the present \(a_p(e^{-v})\) for \(q=1-p\), with the same unnormalized corner trace.
Its [torsion-free tests](../../claims/Yin_C_A1414_v1.md#tests-for-torsion-free-groups) use one common deletion probability for the uniform bound on the specified normalized Gram tests on \(U\).
The individual \(W_\beta\) hypothesis with \(1/(1+\beta)>1-10^{-9}\) remains separate.
I checked that the selected decision and [R1372](Yin_R_A1372_v1.md#finding) cover these uses.
I found no missing substantive source input and used ordinary spectral calculus, Hilbert space identities and integration as background.
This review leaves the earlier dependency chains at their accepted scope and gives no conclusion on \(L_1\) or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1901_v1.md#statement) | Full hypotheses, both thresholds, (1)–(4), family quantifiers and both concentration fractions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1901_v1.md#argument) | Whole proof including (5)–(8), integration, Gram estimate, sufficient condition and scope of the application. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Retention and deletion conventions, squared spectral threshold, corner loss and separate uniform and individual tests. |
