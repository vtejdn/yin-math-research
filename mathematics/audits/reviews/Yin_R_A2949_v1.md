---
author: Yin
---

# Independent review of the minimum index of a sum of lattice images

## Finding

At 2027-01-01T21:09 UTC an isolated agent for Yin, uninvolved in developing the proof, checked the full statement and argument of C2959 v1.
The initial inputs were the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope and the cited mathematical passages.
No prior verdict, development discussion or author defense entered the review.
I find the assertions proved, including the existence of one minimizing lattice for all the indicated lists.
This result concerns finite-dimensional lattice indices and leaves the individual and uniform group determinant questions of A0006 v2 open.

### Divisibility and necessity

Finite index \(m\) puts the sum inside \(m^{-1}\Lambda\), so its basis exists and the change to that basis gives integral \(J M_i\) with \(\det J=m\) after orientation.
This proves common rationality in the original lattice basis, and a common denominator proves the converse for finitely many lists.
The polynomial \(\det(JX)=mP\) gives \(H\mid m\), excluding finite index altogether for irrational \(P\).
The transformed columns generate \(\mathbb Z^d\), so multilinearity expresses \(1\) as an integral combination of their maximal minors.
Dividing those minors by \(m\) gives exact common denominator \(m\).

The order of factors in (6) follows from \(\operatorname{adj}(JX)=\operatorname{adj}(X)\operatorname{adj}(J)\).
All scaled coefficients for \(b_a=I_a/H_a\) therefore act integrally in the same basis, giving (4) with labels retained.
Conversely, adjugates respect similarity, so in any rational basis giving the scaled coefficients integral entries every column used on the left of (7) belongs to \(\mathbb Z[z]^d\).
The determinant contributes \((bH)^d P^{d-1}\det L\).
Any common prime divisor of the coefficients of \(HP\) divides \(H\) by the identity term and contradicts minimality.
Reduction modulo each prime keeps \((HP)^{d-1}\) nonzero, including when \(d=1\).
Thus \(b^dH\det L\) is integral for each minor, proving \(m\mid b^dH\).

### Rationality and the trace test

Commuting orthogonals are simultaneously diagonalizable over \(\mathbb C\), since the inverses also preserve each successive eigenspace.
Each collision of distinct tuples excludes only finitely many integers in the powers construction for \(T\).
Substituting \(z_\ell=x\delta_{\ell0}-c_\ell-t\delta_{\ell j}\) in \(P\) gives the characteristic polynomial of \(T+tM_j\).
Newton's identities and cyclicity give rational \(\operatorname{Tr}(M_jT^u)\) at every required order.
The interpolation matrix has determinant equal to the squared Vandermonde determinant times the product of the multiplicities, nonzero even for repeated tuples.
Hence every \(M_j\) belongs to \(\mathbb Q[T]\).
Separable companion blocks repeated with the factor multiplicities have precisely the same complex eigenspace dimensions as \(T\).
The intertwining pencil is real at real parameters and invertible at \(i\), hence invertible at some real parameter, proving simultaneous rationality.

For several lists the transpose in the original orthonormal coordinates reverses products and sends generators to rational polynomials in themselves by inversion.
For \(B\ne 0\) the inequality \(\operatorname{Tr}(BB^{\mathsf T})>0\) in those coordinates proves nondegeneracy after any common basis change.
Adjugate coefficients lie in the rational algebra, and the \(z_0^{d-1}\) coefficients recover all generators up to nonzero rational factors.
By (4) the unital ring has integral traces, including the trace \(d\) of the empty word.
Inverting the fixed trace matrix on a basis from the ring bounds all coordinate denominators at once, even for infinitely many generators.
The resulting ring span of \(\mathbb Z^d\) contains \(\mathbb Z^d\), lies in a fixed denominator enlargement and is invariant under the ring.
This proves (5) and the equivalence at \(b_a=1\).
For finite rational data, alternating between the searches gives a terminating decision procedure because either a finite violating word exists or this lattice has a basis among the enumerated rational matrices.

### Simultaneous minima and the example

The eigenvalues generate a finite splitting field over \(\mathbb Q\).
For any normalized extension at \(p\), an alternative decomposition of the sum of the two last maximizing exponents increases at least one exponent lexicographically, forcing strictly smaller product norm.
Thus \(\prod_i |f_i|_p=|P|_p=p^{v_p(H)}\) by primitivity.
Each factor is at least one, so only primes dividing \(H\) contribute to (2).
In the common diagonalization the coefficient eigenvalues come from \(H\alpha_{ij}\prod_{h\ne i}f_h\), of norm at most one since \(|\alpha_{ij}|_p\le |f_i|_p\).
This bound persists for singular members of any additional list with its own denominator.
Every mixed product then has rational trace integral at every prime.
The initial list ensures spanning, so the trace argument gives one lattice for the entire collection and both divisibilities force equality separately for each list.

Both reflections have eigenvalues \(1,-1\), giving polynomial \(z_0^2-z_1^2\) and separate index one.
For even \(n\), \(\gcd(2(n^2-1),Q)=\gcd(4,Q)=1\), so (4) for \(ST\) forces \(Q\mid I_1 I_2\) whenever both indices are finite.
The mixed minors of \([I\ T]\) include the entries of \(T\) up to sign, with common denominator \(Q\) since \(\gcd(2n,Q)=1\).
The other two minors are units, verifying attainment on the coordinate lattice independently of the Smith form calculation.

### Source applicability

I found no missing substantive source input in the argument.
[Wil04](../../literature/pdf/Wil04--journal.pdf#page=2), pp. 2, 9, 17 and 20, supports the comparison for separate scales, including the distinction between a finite commuting set and the group it generates.
[The26b](../../literature/pdf/The26b--algebra-20261002.pdf#page=442), Lemma 161.8, Tag 032L, supplies the trace dual method for separable fields.
The matrix argument verifies its own hypotheses above.
I accepted the [The26b valuation interface](../literature/The26b/Yin_U001.md#finite-extension-valuation) for extending \(v_p\) to a finite field extension with unchanged base normalization.
[Tem19](../../literature/pdf/Tem19--notes.pdf#page=3), §1.2.12 at radius one, and [C2936 v1](../../claims/Yin_C_A2936_v1.md#coefficient-norms-under-substitution) agree with the one-variable convention and the maximizing-index argument, respectively.
The multivariable proof is local.
This inspection covers the cited passages and applicability only, with no independent audit of the underlying source theorems or of the other conclusions of C2936.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2959 v1 statement](../../claims/Yin_C_A2959_v1.md#statement) | All hypotheses and conclusions, including the infinite case, simultaneous quantifiers, divisibilities and example. |
| [Finding](#finding) | [C2959 v1 argument](../../claims/Yin_C_A2959_v1.md#argument) | Entire proof, rational form, mixed traces, decision procedure, arithmetic, sharp example and source applicability. |
