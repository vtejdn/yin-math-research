---
author: Yin
---

# Independent review of the Laurent polynomial in C2511

## Finding

At 2026-12-30T06:09 UTC an isolated agent who took no part in developing the argument reviewed the full statement and argument of [C2511 v1](../../claims/Yin_C_A2511_v1.md#statement) for Yin.
The mathematical inputs were those two sections and the relevant statement and coset argument of [C2510 v1](../../claims/Yin_C_A2510_v1.md#statement).
The reviewer saw no earlier verdicts, development discussion or subsequent proofs.
The argument establishes every assertion, including the claim about all roots at every point of the circle, given the specified inputs from C2510.

### The trajectory and its height

One constant \(C\ge 1\) bounds all support ratios, including the finitely many initial ones, so the finite hypothesis of C2510 holds at its required \(N(k,C)\).
Its integral \(f\) and signed restrictions in (2)–(3) give integral initial rows.
If the supports of each row trajectory had finite union, a linear dependence among the \(f(X)X^q\) would give a nonzero polynomial \(fp\) vanishing on the infinite spectrum.
For a row with infinite total support, the fixed left factor \(\operatorname{supp}(f(X))\) preserves the linear upper bound, and the finite number of coset indices prevents the coordinate change from turning the union into a finite set.

Taking adjoints of rows intertwines right multiplication by \(p(X)\) with left multiplication by the polynomial with conjugate coefficients evaluated at \(X\).
Their scalar absolute values agree on the real spectrum.
The coset coordinates permute the orthonormal basis, and compression to all matrix coordinates in the selected cosets preserves integrality and selfadjointness.
Left translations by the subgroup preserve these right cosets and commute with the action, so every trajectory needed for (2) agrees with the uncompressed one.
This reasoning applies again after restriction to finitely many heights.

In the top nonzero lower central quotient of \(\langle x,y\rangle\) of class \(c\ge2\), replacing an occurrence of \(x\) by a central power \(x^m\) kills the commutator and raises its original value to the \(m\)-th power.
Torsion-freeness would kill all the generating commutators, since those in \(y\) alone already vanish.
Thus \(x\) is central whenever \(x^m\) is central for some \(m\ge1\), and quotienting by a primitive cyclic subgroup of the free abelian center preserves torsion-freeness.
The subgroup bound in C2510 applies also to the union of the ascending kernels of successive quotients, so these steps terminate.
The resulting cyclic series must yield unbounded heights at some stage, since otherwise the final row over the trivial group would still have infinite support.

The kernel of the resulting surjection onto \(\mathbb Z\) is finitely generated nilpotent by the same subgroup bound.
The confinement test in C2510 applies to an arbitrary row supported on the strip, with matrix order \(b\) and \(2n+1\) cosets.
It forces an exit by \(b(2n+1)\), since confinement for all powers contradicts unbounded heights.
A nonzero coefficient at each backward step has a nonzero contributing predecessor even in the presence of cancellation.
With jumps of absolute height at most \(D\), the successive new maxima above \(n/2\) give at least \(n/(2D)-O(1)\) distinct heights in absolute value.
The linear support bound therefore supplies a signed height with a uniformly bounded list of elements, each represented by a word of length \(O(n)\) in the current group.

### The finite quotient and the polynomial

In normal coordinates the tail conjugation fixes each cyclic factor, so modulo the next subgroup the displacement of coordinate \(i\) depends only on earlier coordinates.
The triangular multiplication inductively makes the first differences for powers and iterates polynomial in the integer exponent, with the same recurrence determining negative exponents.
This verifies the rational polynomial law and, by bounding one generator step in each coordinate, polynomial bounds for all word coordinates.
Reduction modulo a number coprime to the denominators respects products and realizes every residue tuple, giving order \(q^h\) for modulus \(q\).
The number of selected nonzero differences is bounded independently of \(n\), so their product has a fixed polynomial bound \(C_1n^E\).
For \(r>2hE\) fixed distinct admissible primes, the product of their chosen powers is at least a fixed positive multiple of \(n^{r/(2h)}\).
By coprimality one power fails to divide the product of differences and hence divides none of them, including the vacuous case of an empty list.
This separates the list with \(q^h\le\sqrt n\).

The distinct images at the chosen height send the identity basis vector to distinct basis vectors in the regular representation, so the selected coefficient of \(V(z)B(z)^{j_n}\) survives.
Division by the least monic annihilator of \(V\) leaves zero remainder for every annihilator, in particular the characteristic polynomial.
For the use of Gauss's lemma, the minimum valuation of the coefficients at each prime of \(\mathbb Z[z,z^{-1}]\) is additive under multiplication, by reduction modulo that prime after scaling.
Both monic factors have minimum valuation at most zero and their monic integral product has minimum zero, so both minima vanish at every prime.
This verifies integrality for \(M\) and its monic irreducible factors.
If \(M\) were constant in \(z\), the recurrence would confine all exponents to absolute value at most \(D\deg_t M\le Db|Q|\), contradicting \(|l_n|\ge n/2\) for large \(n\).
Thus some monic irreducible factor depends on \(z\).

### Spectral inclusion and exceptional parameters

Fix \(z\) on the circle, the quotient, the rows \(w_j\) and \(p\).
One thickness \(R\) covers the supports before and after the polynomial action.
Polynomial growth forces a sequence of radii with ball size ratio at \(r+R,r-R\) tending to one, since a uniform ratio above one would give exponential growth in steps of \(2R\).
In the interior the coefficient of an input letter \(s\) uses the multiplier at \(gs^{-1}\), giving \(\pi_z(s)\pi_z(g^{-1})\) in precisely this order.
The common right unitary factor in each block preserves the squared norm summed over the \(|Q|\) copies.
The outer and inner boundary errors together are bounded by a fixed constant times the difference of the two ball sizes, negligible after normalization.
This transfers (2) to all generated rows for each fixed choice of data.

The generated row space is invariant under the Hermitian matrix, and for a real eigenvalue \(\mu\) outside \(K\) the polynomial \(1-(t-\mu)^2/L^2\) with \(L>\max_{t\in K}|t-\mu|\) contradicts the transferred estimate on an eigenrow.
Only the spectrum on this row space is needed.
Flattening the first \(\deg_t M\) matrix powers with left factor \(V\) gives a nonzero Laurent minor by minimality.
Away from its finitely many zeros, the specialized relation still has least degree over \(\mathbb C\), and annihilating the rows of \(V\) is equivalent to annihilating their invariant span.
Consequently every root of the specialized factor lies in \(K\) there.
At any limiting parameter the ordered root tuples from these regular parameters have cluster points in the compact set \(K^{\deg_t F}\).
Monicity and convergence of the coefficients identify every cluster point with the same ordered tuple of roots, including multiplicities.
This gives inclusion and continuity even at a drop in dimension.
Real coefficients on the circle imply invariance under inversion by conjugation and the Laurent polynomial identity principle.
Constancy of all ordered roots would force every coefficient to be constant, so at least one root varies and has a nontrivial interval as its image by connectedness of the circle.

### Scope of the evidence

The two passages of C2510 below supply the project inputs used here.
The review checks their applicability and does not re-audit the proof of C2510 or its own dependencies.
The elementary coefficient argument above verifies the use of Gauss's lemma directly.
The reviewed text names that lemma without a bibliographic locator, and this review makes no independent bibliographic attribution or Task completion decision.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2511 v1 statement](../../claims/Yin_C_A2511_v1.md#statement) | All hypotheses and conclusions, including irreducibility, inversion symmetry, all roots on every circle fiber and the interval in the spectrum. |
| [Finding](#finding) | [C2511 v1 argument](../../claims/Yin_C_A2511_v1.md#argument) | Complete proof from the integral row through height selection, finite quotient separation, spectral transfer and specialization. |
| [Finding](#finding) | [C2510 v1 statement](../../claims/Yin_C_A2510_v1.md#statement) | Linear support bound through the required finite time, integral polynomial and signed coset restrictions in (2)–(3) with all their forward powers. |
| [Finding](#finding) | [C2510 v1 coset argument](../../claims/Yin_C_A2510_v1.md#keeping-a-row-inside-a-finite-list-of-cosets) | Subgroup generation bound, right coset compression and the arbitrary-row confinement test with matrix order times coset count. |
