---
author: Yin
---

# One integral matrix for joint binary word tests

## Finding

At 2026-12-31T17:53 UTC I found the full statement and argument of C2784 v1 valid with the indicated fixed inputs.
I performed an initial independent review in an isolated agent context, with no part in developing the proof.
I read the claim and the contract, then the specified graph and dimension passages and the torsion-free implication.
I received no prior findings, development discussion or author defense.

The rational coefficients are constants of the fixed expressions.
For a rectangular affiliated matrix \(a\), the equations \(y=a^*w\) and \(a^*(ay-v)=0\) put \(y\) on the initial support and prescribe \(ay\) as the final-support component of \(v\).
Thus the graph construction works for matrix relative inverses with vector variables, including singular matrices.
The auxiliary variables can be chosen separately for every operation.
The cubic relation followed by a word uses at most \(m+3\) actual letters, so the stack uses at most \((m+1)(m+3)\) before expansion.
Renaming slots and clearing the finitely many denominators gives the required finite list independently of \(d\).

On the affiliated kernel with output zero, the input selector has image \(\ker T\) and kernel given by adding the input-zero equations.
Polar decomposition therefore gives the difference in (4) in rectangular sizes.
For the positive tail, the output compression of the graph projection dominates the corresponding compression from the system kernel with equal support.
The restricted output selector on the system kernel accounts for the entire kernel of the augmented matrix \(M_T\).
Subtracting this kernel in the singular-value comparison gives the C516 bound at \(u/\sqrt{1+u^2}\), with no auxiliary nullity charged to the tail.
Square padding shifts the two nullities by integers and leaves the positive counts unchanged.

In the absence of the first alternative, each retained strict intersection costs at least \(1/h\) in summed trace, starting from \(k\).
The next candidate row is always covered by the stack bound, and a redundant row stays redundant after restriction.
Splitting off the last letter shows that the next affiliated kernel consists of the current columns sent back into that kernel by every letter and adjoint.
Consequently one equality gives stability, and \(m=kh\) strict steps force zero even starting at full trace.
Taking adjoints of the two invariance equations gives reduction, and the compressed unitarity equations give bounded unitaries.
Within this part the pair kernels commute, and adjoining pair rows to the original relations tests every intersection by the same selection argument.
Inclusion-exclusion gives at most \(m\) nonzero atoms.
On an atom two distinct classes outside the identity class would give three injective factors with zero product.

The rows for \(p\) alone fix \(T_0\) before choosing an extension, test projection or accuracy.
Their expansions cost at most \(8\sqrt m\,e^{-t}\) in the column norm since \(Q\le q\) identifies the constant terms.
On the original input the state divides the summed trace by \(k\), accounting for the single factor \(1/k\) in the discarded trace.
Indeed \(eQ\) has initial projection \(Q-Q'\) and final projection bounded by \(e\).
On the singular subspace above \(e^{-t/2}\) the inverse has norm at most \(e^{t/2}\), so (5) follows from \(eQ'=0\) and right contraction in \(L^2\).
For each word the norm on \(p\) at the actual tuple is \(\|pQ'\|_2\), while the full ideal squared norm is \(\varphi(Q')\).
The loss on comparing the squared norms on \(p\) is at most \(2e^{-t}\), proving (6) even when \(Q'\) commutes with neither \(p\) nor the addresses.
The zero kernel projection is covered by (5), and a full kernel permits the zero test.

For a nonconstant prefix, absence of a witnessing pair on an atom would force its partition to refine the two bit classes and hence coincide with them.
The product of the selected differences kills all actual atoms, and its at most \(2^m\) words are covered by (1) and (6).
On each ideal corner where all pairs disagree its modulus is \(|U_a-e_a|^l\).
The Haar mass below the threshold \(s^m\), including equality, is \(2\arcsin(s^{m/l}/2)/\pi\le s\) for \(0<s\le1\).
Inversion and positive integer powers preserve Haar law in the commutator example.
Compressing the spectral lower bound on the remaining part by \(Q'\) gives the claimed cost \(s+O_m(s^{-2m}e^{-t})\).
Even with overlaps, the sum of the covering projections dominates the projection onto all addresses outside the exceptional set.
Each exceptional prefix has mass at most \(2^{-r}\), with at most \(2(l+1)\) such prefixes.
With the specified \(s,r\), the two terms in the cost are of order \(e^{-t/(2m+1)}\), the count is at most \((1+t)^{2m}\), and \(2^{-t}\le e^{-t/(2m+1)}\).
These bounds give (2) uniformly in the ideal system.

Nested tests give \(T\beta(T)\le\int_0^T\beta(t)\,dt\), and changing variables for the same \(M\) gives the factor \(2/k\) in (3).
Unbounded negative parts on a finite list force unbounded negative parts on one template, with uniformly bounded positive parts.
Restriction to the subgroup generated by its labels preserves the trace by right cosets.
For \(h=1\) a nonintegral nullity on a torsion-free group violates complex strong Atiyah, so the supplied C1114 implication gives individual divergence on some torsion-free group, possibly another one.
I checked that implication as an input only.
This review covers the claim and its stated interfaces, without a new audit of the earlier proofs or external sources, and gives no completion finding for A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2784 statement](../../claims/Yin_C_A2784_v1.md#statement) | All joint tests, both alternatives, uniform estimates and family consequences. |
| [Finding](#finding) | [C2784 argument](../../claims/Yin_C_A2784_v1.md#argument) | Whole proof, from finite graph systems and stability to the single spectral cut, prefix covering and integration. |
| [Finding](#finding) | [C516 comparison](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Positive small singular values in (1) for rational expressions. |
| [Finding](#finding) | [C516 graph](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graph system (3), relative inverses and output selector comparison. |
| [Finding](#finding) | [C1362 dimensions](../../claims/Yin_C_A1362_v1.md#integral-matrices-for-the-kernels-and-the-positive-tails) | Kernel difference and positive tail in (6), including padding. |
| [Finding](#finding) | [C1114 implication](../../claims/Yin_C_A1114_v1.md#statement) | Final torsion-free implication only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Summed omitted-zero convention and scope of individual and uniform failure. |
