---
author: Yin
---

# Independent review of self-intersections and mixed moments at computable orders

## Finding

At 2026-12-28T10:19 UTC I found the full statement and argument of [C2180 v1 as proposed](../../claims/Yin_C_A2180_v1.md#decision-initial) valid in both scopes.
I reviewed for Yin in an isolated agent context with no role in developing the proof.
I read the fixed proposal and then the needed parts of its three inputs, without prior findings, development discussion or author defenses.

Positivity identifies the kernel of the sum with the intersection.
The width of \(A\) gives \(\tau(P)\ge m\), and disjointness at the sample gives \(2\tau(P)\le 2m\).
One fixed power of \(I-T_1/C\) has trace below one.
Its finite expansion uses only finitely many words, so eventual agreement for each word suffices to force the same strict bound for \(T_n\).
The limit is the nullity, hence zero under integrality.
The unrestricted equivalence with deletion uses the universal quantifiers of C2090, including passage to finitely generated support.

The two cyclic retractions of C447 work with trivial marks as well.
Consequently one can start the successive amalgams at any finite induced diagram, with the opposite list freely embedded in both factors at every addition.
This ensures that testing a vertex word in its finite diagram loses no relations.
Left translations preserve the relative free word, and simultaneous index shifts preserve its defining pattern.
Thus \(x,v_e^l yv_e^{-l}\) recover precisely the marked pair in (3), including trivial marks for \(l=0\) or disallowed \(e\).
The two deletable factors and fixed linearization of C2174 apply at one common marking size.

For a final value \(z\) the propagated columns at offset \(p\) are \(v_e^{p-l}z\) and \(v_e^p yv_e^{-l}z\).
This gives (3) at the right boundary and squared norm \(2(l+1)\|z\|^2\).
Interior values kill the adjacent intervals, infinite intervals have probability zero, and the \(l+1\) origin positions cancel the trace divisor \(l+1\).
The independent marker factor commutes with every \(t_e\), so packing multiplies the dimension by \(\theta^r\) with one moving occurrence.
All inverse gates are fixed, and the free rows are fresh over the base before adjoining the shift.
The shift extends by fixing those letters.
These operations preserve torsion-freeness and give finite generation after adjoining the shift.
In the first scope the pattern is decidable and the extra relators enumerable, sufficient for the embedding into \(U\) with unchanged coset traces.

Eliminating \(h\) in \(\Gamma\cap s^e\Lambda\) restores exactly the missing equation with \(t_e\).
The Fourier multiplier of \(b\) vanishes only on a null set, so the block change of variables is invertible in affiliated modules.
Since \(b\) commutes with both equation matrices, \(AW=2b\,\operatorname{diag}(C_0,D_1)\) gives the asserted kernel.
Odd conjugation exchanges the two block columns of \(W\), and applying \(s^{-n}\) to the second intersection gives the negative index.
The table kills that term and both terms at the sample.
The shift component ensures infinite order.

Every base word tested during free product reduction retains the order of its original letters.
In any intervening segment the shifts from one source factor remain in a single free subgroup even after deletions.
Hence the reduced relative position, or its inverse, has at most \(k\) alternating blocks regardless of the lengths within factors.
Only \(i=0,e=n\) can meet (2), and then \(2l\le k\) forces trivial marks, matching the sample.
Relabelling preserves coincidences of vertices, and the separate factors have identical tests.
Every term of a polynomial replacing a projection uses one side only, so bounded strong convergence gives the mixed traces without increasing the factor count.

The finite diagonal maximum has increasing computable approximations and eventually dominates each total computable order separately.
Adding the growing cardinality approximation therefore enumerates the required deletions.
For finite \(W_j\) the geometric tail starts at exponent \(F_0(n)+|W_j|+3\), giving a nullity below \(2^{-F_0(n)}\).
For any computable positive rational threshold one can compute a dyadic power below it, so the nullities are eventually strictly below the threshold.
Infinitude of \(W_j\) gives exactly the injective indices beyond the sample, and the finite-prefix witness test gives the stated many-one completeness.
C2174's relative halting argument excludes enumeration in \(0'\), which decides the word problem of \(U\).
Even finitely many exceptions to a proposed lower bound could be hard-coded away, contradicting this exclusion by the decreasing rational moment test.
In the unrestricted scope the three overlapping intervals for the digits give the full closed range from zero to \(2\gamma\theta^{F(n)+3}/(1-\theta)\) with constants independent of \(D\).
The zero prefix protects length \(2F(n)+1\).
Each scope thus supplies infinitely many failures of injectivity under the respective assumed failure of integrality.

The cited project inputs cover the substantive uses inspected here.
I found no missing source at these interfaces and did not re-audit their upstream proofs or external sources.
This finding decides neither integrality question and does not assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2180_v1.md#statement) | Both equivalences, strengthened tests, oracle assertions and conditional realizations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2180_v1.md#argument) | Whole proof including (1)–(6), the factor bound, projection limits and both choices of table. |
| [Finding](#finding) | [C2174](../../claims/Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Scopes, deletable factors, diagrams, linearization, endpoint and interval data, packing, square reduction, embedding, expansion and oracle arguments as used here. |
| [Finding](#finding) | [C447](../../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Pair embeddings, fixed mark words and retractions including trivial marks. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal deletion equivalence in the unrestricted scope. |
