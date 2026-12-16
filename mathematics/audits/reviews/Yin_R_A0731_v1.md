---
author: Yin
---

# Integral rank tests via a minimal corner and one block elimination

## Finding

On 2026-12-16T12:41 UTC an isolated agent for Yin independently checked the full [C779 candidate](../../claims/Yin_C_A0779_v1.md#decision-initial) at Git blob `fc38988e51ba63ca8c8c9e5d822443df18ccd990`.
The reviewer took no part in its development and received the fixed candidate and review scope without proposer discussion, defenses or earlier findings on this argument.
The initial conclusion came from the proof and its mathematical inputs, without relying on any earlier review verdict.
Both statements follow, including the stated power, the exact output least common multiple and the simultaneous restrictions on the tests.
These are reductions of the three conjectures, which remain undecided by this argument.

### The corner and tensor calculation

In [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) the graph equations for relative inversion use adjoints and auxiliary coordinates over the original ring.
They apply to the unital involutive ring \(\mathbb QH^j\).
Taking \(p=I\) in its (8) expresses a projection trace as the difference of the nullities of the full system and its auxiliary part.
Clearing rational denominators preserves both nullities.
The product of the chosen finite subgroups realizes \(L^j\), and every finite subgroup order divides it by projection to the factors.
Tensoring with the remaining averages divides rank by \(L^{N-j}\), so the assumed lattice at \(N\) forces precisely the required inclusion in \(L^{-j}\mathbb Z\) at \(j\).
Each nonzero corner element therefore has both supports equal to \(e_j\), with inverse given by its relative inverse.

For a nonzero remainder \(p\), the join of the conjugates of \(e\) is the identity in the factor, so some \(a=pge\) is nonzero.
Then \(a^*a\) is a nonzero corner element and \(ab=a(a^*a)^{-1}a^*\) is the left support of \(a\), of trace \(1/L\) since the right support is \(e\).
Orthogonality gives \(b_i a_j=0\) for \(i\ne j\).
The rectangular coordinate maps identify the range modules with the same trace before normalization, so the corner rank is \(L\) times the original rank.
For \(L=1\) the identity maps suffice without the factor hypothesis.

Subgroup inclusion acts on copies indexed by right cosets and preserves relative inverses.
Products of entries in separate coordinates thus lie in the regular closure and have both supports under \(e_j\).
For the row \(R=(u_i)\) in the corner, \(f=(e+RR^*)^{-1/2}\) satisfies \(fRR^*f\le e\) and is invertible as an affiliated element there.
The bounded \(fu_i\) remain independent in the trace Hilbert space by faithfulness.
Their alternating tensor is nonzero, so the original tensor is a unit in the product corner.
For the corner kernel projection \(p\) of a nonzero linear combination, the \(u_i p\) are dependent, so the tensor kills \(p^{\otimes j}\) and forces \(\tau(p)^j=0\).
This checks the adaptation of [C96 v1](../../claims/Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings) without requiring \(f\) to lie in the regular closure.

### The power bound

After scalar normalization and the coordinate change every entry is in \(V_1\).
Multiplication by a fixed variable preserves lexicographic order in the homogenized list and carries each right dependence to a right dependence, even if \(B\) is noncommutative.
Every immediate predecessor of a retained monomial is therefore retained.
Summing the incoming weights gives \((h+1)d_{h+1}\), bounded by the available outgoing weight \((h+s+1)d_h\).
For a maximal invertible square of size \(a<r\), putting \(h=sa\) gives
\[
 (a+1)d_h-a d_{h+1}\ \ge\ \frac{d_h}{h+1}>0,\qquad
 \binom{h+1+s}{s}\le\binom{sr+1}{s}.
\]
The second bound controls the actual number of coefficients from \(B\) in each expansion, so alternation applies throughout \(V_{h+1}\).
The first bound gives a nonzero pair \((v,w)\in V_h^a\oplus V_h\) in the right kernel of \((Y,-u)\).
Invertibility of \(Y\) forces \(w\ne0\), hence \(w\) is an affiliated unit.
Multiplying a nonzero Schur entry on the right by \(w\) would put it in \(V_{h+1}\) while keeping it nonzero, making both the product and the entry invertible in the ambient corner.
Bordering \(Y\) by that row and column would contradict maximality.
Thus the normalized rank is \(a\).
At \(a=0\) every nonzero entry would itself be a unit, and \(a=r\) already gives full rank.
When \(s=0\) the bound is one, and \(s=1\) gives the uniform degree-one size bound of C96 v2 in the torsion-free case.
For \(d\) distinct original coefficients, \(d\ge s+1\) and the recursion of C96 v1 has \(k_i>d\) since \(\binom{kM_i+d}{d}\ge\binom{2k}{k}\ge2^k\) for \(k\le d\).
Thus \(M_r\ge(s+2)^r\ge sr+1\), so its final binomial bound exceeds (1) for the torsion-free comparison.

### The restricted tests

The finite-support reduction keeps the orders realizing every prime part of \(L\).
For the finitely presented class the original group is retained.
In a free product the finite subtree spanned by a finite orbit has an invariant center, giving a fixed vertex since there are no edge inversions.
Thus adjoining \(C_L\) and free letters preserves \(L\), and reduction of free words gives the required infinite conjugacy classes.
After taking the power, adjoining \(C_M\) preserves \(M=L^N\), also for \(M=1\).

In [C561](../../claims/Yin_C_A0561_v1.md#the-two-lists) the commutator has infinite order by reduced HNN words, yet has trivial image in finite-dimensional linear representations since the centralizers of \(J\) and \(J^2\) are nested with equal dimension.
In each list the distinct-residue pair prohibits cancellation except immediate reversal, and the loops combine only into nonzero powers of infinite-order labels.
The vertex embeddings follow, and the only pure powers of the first letter in the edge group have exponents divisible by \(n+10>1\) for a marking of length \(n\).
The first vertex group consequently fixes only its vertex.
Its trivial center forces the whole center to be trivial.
The relations express all generators in the two letters and kill both letters in every finite-dimensional linear representation over any field, so a finite conjugacy orbit is a singleton by its permutation action.
Finite subgroups conjugate back into the input, and the presentation uses only finitely many additions for a finite marking.
This verifies the restrictions together, including preservation of torsion-freeness and finite presentability where required.

The division closure is adjoint-stable since adjoints preserve actual inversion.
If every nonzero corner element \(x\) were injective on \(e\), then \(e(x+1-e)^{-1}e\) would give its inverse there.
Splitting and division-ring elimination would then give the forbidden rank lattice.
For a resulting singular nonzero \(x\), the function \(t/(1+t)\) on \(x^*x\) preserves the support, giving \(0<\delta<1/M\).
The recursion (13)–(19) of C12 uses only ring operations on the coefficient blocks and actual invertible denominators, so constant rational group-ring inputs suffice.
Solving for the last column of \(P^{-1}\) gives first entry \(A-BQ^{-1}C\).
The upper right block of \(W^{-1}(W^{-1})^*\) is \(c^{-2}P^{-1}E_j\).
The bordered Schur complement is the identity off \(e\) and \(-c^{-2}z\) on \(e\), so its full nullity is exactly \(\delta\).
Clearing denominators and taking the Gram matrix preserve the kernel.
Conversely the complex lattice controls the division closure by the regular-closure trace calculation.
The border also works directly for any nonzero positive contraction in (4), without identifying the rational and division closures.

### Source scope

I checked [Lück's 1 July 2002 manuscript](../literature/Luc02/readme.md#yin-edition), Definitions 1.1–1.2, 1.8 and 1.10 (printed pp. 15, 17, 21) and Lemma 9.4(4) (pp. 337–338).
Inversion of group indices interchanges left and right regular conventions and fixes the identity vector, preserving the summed projection trace.
The lemma identifies the factor criterion for arbitrary discrete groups, which C779 proves in the needed direction by square summability.
I used the [regularity and support facts](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and the recorded DW13 v3 [normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) and [tree action](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) for injective edge maps.
I checked applicability at these interfaces without reauditing the foundational source proofs.
The comparison with C96 v2 supplies no premise, and none of C561's filtration or universal-group conclusions is needed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Single power](../../claims/Yin_C_A0779_v1.md#a-single-direct-power) | Hypotheses, (1)–(2), enlargement, torsion-free case and size comparison. |
| [Finding](#finding) | [Tests](../../claims/Yin_C_A0779_v1.md#three-equivalent-tests) | All three classes and tests, simultaneous restrictions, (3)–(4) and exact denominator. |
| [Finding](#finding) | [Corner](../../claims/Yin_C_A0779_v1.md#trace-and-the-minimal-corner) | Regular closure, padding, supports, splitting and rank scaling. |
| [Finding](#finding) | [Alternation](../../claims/Yin_C_A0779_v1.md#independent-coefficients-in-a-corner) | Common bounded multiplier, tensor separation and corner kernel. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_A0779_v1.md#eliminating-one-invertible-submatrix) | Weighted count, right kernel, maximal block, endpoints and free product. |
| [Finding](#finding) | [Small nullity](../../claims/Yin_C_A0779_v1.md#a-small-positive-nullity-over-the-integers) | Extension, conjugacy, contraction, Schur border, Gram matrix and converse. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Finite systems over rational coefficients, supports and subgroup inclusions. |
| [Finding](#finding) | [C96 v1](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Affiliated alternation and comparison with its degree recursion. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Embedding, edge lists, finite subgroups, presentations, generation and linear images. |
| [Finding](#finding) | [C12](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Realization recursion at constant inputs with actual inverses. |
| [Finding](#finding) | [C96 v2](../../claims/Yin_C_A0096_v2.md#statement) | Uniform one-parameter degree-one bound for comparison only. |
