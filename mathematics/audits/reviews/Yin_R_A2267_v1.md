---
author: Yin
---

# Independent review of two-parameter approximation in the dyadic recursion

## Finding

At 2026-12-29T09:37 UTC I found the full statement and argument of [C2299 v1, initial decision](../../claims/Yin_C_A2299_v1.md#decision-initial) valid at the declared input interfaces.
I reviewed the proposal for Yin as a separate agent who took no part in its development.
I received the fixed proposal, checked its mathematical inputs and the meanings of the row assertions, and formed the finding without development discussion, author defenses or prior reviews of this argument.

### The fixed expression

The lamp choices of C2296 meet the hypotheses of the marker construction of C2297.
Joining the last four systems allows the required finite permutations of stream pairs, with independence of the bits still coming from disjoint lamp sites.
The first system remains a direct factor, which matters for reading variable powers of transfers.
In C2197 (5) all three shifts can be raised to powers read on the corresponding marker partitions because the array factor is independent and the resulting operators are diagonal on these partitions.
The commutator distinguishes the prescribed predicate by the support of its difference from the identity.
Only finitely many decidable tests are needed, so the array groups preserve finite generation and the required amenability, torsion-freeness or recursive presentability in each case.
This permits the universal embedding in the first row, with the same trace and operators on each copy in the coset decomposition.

In C2297 (6) the visit at position \(r'\) reads \(i=n-r'\), and \(k_n=M_{n-1}\ge M_i\) for \(1\le r'\le n\).
The threshold return under \(t^2\) now has length \(2^{M_i}\), hence weight \(a_i\) at step weight \(1/2\).
There is no contributing visit for \(n=0\).
The first return to the first marker also gives \(h^{n+1}\), so division by \(h\) and relative inversion recover \(h^{-n}\) on \(F_n\).
All of (4) therefore uses fixed operations even when the intermediate sequence is unbounded.

The five independent events in \(Q_j\) give trace \(2^{-20-2n-k_n-l}=d\,2^{-j-1}\), since \(2n+k_n=M_n\).
The consecutive blocks have length \(2n+2\), giving the asserted law and total support trace.
On the invariant sector \(P_n I_i J_{n-i}\), the stop \(q_b\) tests only \(Z_{2i+b}\).
The first positive return under \(t\) has length \(2^{l+2}\), hence the return under \(t^4\) has length \(2^l\), including one step at \(l=0\).
The weight is scalar on this sector and the unweighted adjoint cancels the displacement.
This verifies (5) for both parameter choices.

### The two rows of the unitary

The single reduction places the removed zero at level \(-1\).
The inverse reduction in a different system leaves level one free, so exchanging the two pairs in a transfer leaves no additional restriction.
An odd \(l\) decreases without changing \(i\), whereas a positive even \(l\) requires \(i\) to decrease by one and the \(J\) index to increase by one.
At \(l=0,\ n>0\), the \(J\) index starts at \(n\), leaving one zero after \(n-1\) transfers.
Moving that zero and \(2n-2\) from \(E\) gives \(Z\) index \(2n-1\) and \(E\) index \(k_{n-1}\), including \(n=1\).
These powers are read before reducing the independent \(F\) index.
The final reduction in each case leaves exactly one prescribed negative-level bit, whose two values partition \(Q_{j-1}\).
This gives (6) and orthogonality across all images.

In the \(e\) corner the kernel of \(e-L_0\) lies in \(c\), so the range support of \(e-L_0^*\) dominates \(p\).
Thus \(Y=p+L_0^*Y\) in the affiliated ring and \(Y^*Y=p+Y^*L_0L_0^*Y\) by orthogonality.
Subtraction there gives \(V^*V=p\) without taking any trace of an unbounded square.
The range lies in \(c\) and \(\tau(c)=\tau(p)=d/2\), proving \(VV^*=c\).
In each column the initial projections are \(c,p\), and in each row the final projections are complementary in \(e\).
The upper row gives \(X^2\) by \(\lambda_j=\lambda_{j-1}^2\), the lower row gives \(e/2\) from \(Xp=p/2\), and \(cXp=0\) kills the cross terms.

### Limits and rank gaps

The series for the arc converges absolutely for \(|r|<1\).
There the decreasing coefficients give \(a_n\le x_n<a_n/(1-h)\) for \(0<r<1\), hence strict \(0<y_n<a_n\) and uniform convergence as \(r\downarrow0\).
Each \(Q_j\) contributes to the rank difference and contributes at least \((d/2)\log 2\) to the negative logarithmic integral.
For the rational choices the same bounds hold for \(n<s\) because \(2a_s\le a_{s-1}\).
At \(s\) one has \(y_s\le2\delta\), and beyond \(s\) the lower bound on \(x_n\) gives \(y_n\le 2h/(r\delta)=2\delta^2\).
Both choices give uniform convergence after taking the powers by \(m2^{1-m}\le1\), and the difference of the squares costs at most \(\|T-X\|\).
For fixed \(s\), \(1/y_n=(x_n^{-1}+r x_n)/(1-h)\) grows at most exponentially in \(n\).
After multiplication by \(2^l\) the logarithm on each atom has weight \((d/2)2^{-M_n}\), so the negative logarithmic integral converges by summability of \((n+1)^2 2^{-M_n}\).
For each fixed block its contribution tends to \((d/2)(2n+2)\log 2\) as \(s\) increases, forcing divergence of the negative integrals by finite partial sums.

Under \(D(G)\) both rank gaps of C2296 apply with \(d_*=d\), the atom masses just verified and the same finite expression for all complex slots.
Here the displayed algebraic formula for \(B\) applies also to affiliated evaluations, independently of the positive contraction estimates.
The unconditional example uses amenability for \(D(G)\).

### The three equivalences

Write \(H=U(Y\oplus Y)U^*\), \(Q=U(P\oplus P)U^*\) and \(E=0\oplus f\).
Then \(\|(H-1/2)E\|_2\le\epsilon\) and \((H-1/2)^2\ge\epsilon(1-Q)\), so \(2\tau(P)=\tau(Q)\ge\tau(E)-\epsilon\) without commutation of \(Q,E\).
For a fixed nonzero first row entry \(A\), the error after right multiplication by \(U\) bounds \(\|(1/2-Y^2)AP\|_2\) by \(\epsilon+\sqrt\epsilon\) since \(A\) is contractive.
The left factor dominates \(1/4\).
Full rank from the corresponding assertion in C2296 allows one fixed cutoff \(b>0\) for \(|A|\) with mass below \(b\) less than \(d/4\) in every extension.
Thus \(\|AP\|_2^2\ge b^2((d-\epsilon)/2-d/4)\) contradicts convergence to zero.
Conversely the rational choices under each failure give vanishing tracial error since the matrix trace of the identity is two.
This proves the two stated tests for each row, with a lower bound allowed to depend on \(G,U\).

The cited project inputs cover the substantive uses I identified.
I took those inputs at their stated scopes and did not re-audit their full proofs or external sources.
This finding gives no decision on the underlying Tasks.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2299_v1.md#statement) | Both parameter choices, support, logarithms, rank separation and all three equivalences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2299_v1.md#argument) | Whole proof including the fixed expression, unitary, limiting estimates and both directions of the tests. |
| [Finding](#finding) | [C2297](../../claims/Yin_C_A2297_v1.md#decision-reviewed-analytic-curve) | Joint actions, marker and threshold returns, partial sums with the changed lengths. |
| [Finding](#finding) | [C2296](../../claims/Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion) | Lamps, embedding, level permutations, scalar full rank for the row assertions and both uniform rank gaps. |
| [Finding](#finding) | [C2197](../../claims/Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | The three-coordinate array calculation in (5) for the joint predicates. |
