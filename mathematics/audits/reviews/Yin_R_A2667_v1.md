---
author: Yin
---

# Modular annihilators of the original translated trial columns

## Finding

At 2026-12-31T06:06 UTC an isolated agent for Yin independently checked the full statement and argument of [C2684 v1](../../claims/Yin_C_A2684_v1.md#statement).
The reviewer had no part in developing the proof and received the fixed mathematical texts below and the Task contract, without development discussions, defenses or prior review findings.
The argument establishes the stated necessary conditions, including the common exponent and both assertions about primes.
I found no mathematical gap.

### The columns before and after reduction

The stage \(t\) starts with \((C'_j)^t h^t/Q^t\) on the selected coordinate.
The pivot uses \(Q_g\mid Q\) after canceling the common multiplier, and the triangle entries commute with \(h\).
Thus the stage factor in C2008 (3) applies before any choice of \(Y\) or any graph restriction.
C2006 counts the products of group labels before expanding \(h^t\) and before multiplying by \(Y\).
Summation over the polynomially many rows, stages and columns still gives a fixed polynomial bound, independently of the translating words.
The two final substitutions each take one input per block.
The inverse column of the degree completion block is \((0,0,-2,2,1)^{\mathsf T}/3\), as checked by multiplication, and the last edge block uses \(z=D_g^{-1}e_\alpha\).
The common choice \(3d_z\) therefore suffices in (4), including for variables retained through either substitution.

More importantly, each original \(a-1\) row has an incident path after splitting.
Its first variable is the signed translate from the path equations, and its prescribed first completion gives a fifth variable equal to minus one third of that value.
The edge replacement keeps this fifth variable and attaches the whole column of its multiples by \(-z\).
After clearing, the resulting scalar factors include \(d_z\) and all entries of \(d_z z\) up to sign.
Any common prime divisor would reduce the least denominator.
For a vanishing right combination, projection onto each separate \(w_i\Gamma\) and removal of the left translations give these multiples of \((a-1)f_j\) with no other input column present.
Their integer Bézout identity works modulo every \(M\) coprime to \(Q\), even if \(M\) shares factors with \(3d_z\).
Invariance under left translation by \(a\) forces the finitely supported \(f_j\) to vanish on each infinite orbit.
This proves independence directly over each residue ring, including modulo three.

### The common exponent

For fixed \(\theta\), \(m\asymp P\) and \(\log(KL^C)=o(P)\), so the specified \(u\) is eventually positive and \(u/m\to1\).
For \(A\mid C'_j\) and \((A,Q)=1\), stages \(t\ge u\) vanish modulo \(A^u\).
Each earlier power of \(h\) uses at most \(2^{t+1}-1\) positive words, giving at most \(K L^C 2^u\le 2^{m-4}\) sites after multiplication by \(Y\).
No coefficient bound enters.
On a left coset of the free subgroup a longest word of a nonzero multiplier admits at least \(2^{m-1}\) uncanceled positive suffixes of length \(m\).
Maximal length fixes the prefix and suffix uniquely, and the resulting coefficient multiplier is a unit even modulo a prime power.
Consequently an excess \(p\)-denominator of \(E\) in \(d_*YX_j=Eh^m\) would give a nonzero multiplier with zero product modulo \(p\) after minimal clearing, since \(p\mid A\) implies \(p\nmid Q\).
The same support comparison now forces zero product modulo every \(p^{u\nu_p(A)}\).
Combining the prime powers and reducing to \(M\mid A^u\) gives the asserted right module map with the independence just proved.
The empty index set is harmless.
For \(M=A\) multiplication by the unit \(Q\) gives the fixed integral representatives \(Z_{j0}\).
Primitivity keeps \(Y\) nonzero over every prime field.

### Prime and column counts

In C1108 the outer coordinate \(b_0\) takes each value from \(0\) to \(s-1\) equally often in each copy.
The signed weights and \(d=20\) give the index \(n_0=84(s-1)+1\) of C2684, with the repetitions in C2537 preserving multiplicity.
For \(p\le s\), subtracting one from \(N_0\) decreases its first nonzero base \(p\) digit at position \(v\) to a digit \(d_v<p-1\).
The chosen \(b=(d_v+1)p^v\) has an unattainable digit in the expansion modulo \(p\) and is below \(s\) whenever \(p^{v+1}\le s\).
Otherwise \(v\ge1\) and \(p^{2v}\ge p^{v+1}>s\), so three distinct exceptions would force \(N_0>s^{3/2}\).
The entry with \(b=2\) has absolute binomial factor \(42(s-1)n_0\), covering \(2,3,7\) for large \(s\).
Independence modulo \(p\) keeps the resulting vectors nonzero on reduction from \(p^u\).

For \(b=\lfloor s/2\rfloor\), the factorial floor differences give \(\binom tb\mid H_s\) and \(p^{\nu_p(A)}\le n_0\) for \(p\mid A\).
In particular \(n_0=o(P)\) separates all such primes from \(Q\).
The binomial product identity makes every \(H_s\binom{n_0}t\), \(b\le t<s\), divisible by \(\binom{n_0}b\), hence so is their gcd \(H_s A\).
Each prime power in \((\lceil n/2\rceil,n]\) contributes one to the corresponding valuation of the central binomial coefficient.
Iteration costs at most \((2s+O(\log s))\log 2\) in \(\log H_s\).
Since \(\tfrac12\log160-\log4>1\), the resulting lower bound exceeds \(s\) for large \(s\).
Only primes at most \(\sqrt{n_0}\) can repeat, with loss at most \(\sqrt{n_0}\log n_0=o(s)\).
This yields (3), at least \((s-o(s))/\log n_0\) distinct primes, and the common set of \((s-b)D/s\ge D/2\) columns.

### Applicability and sources

C2006 (1) implies its exact divisibility under its original hypotheses, and dividing by the content of \(Y\) preserves rational divisibility and support.
The argument from divisibility allows arbitrary overgroups and uses neither complex injectivity nor torsion-freeness.
In a torsion-free instance the nonzero factors over each successful prime field lie in that same group ring.
No realization of the hypothesis, characteristic-zero zero divisor or resolution of either lower-bound question in A0006 v2 follows.

The cited construction and support inputs suffice at the indicated interfaces.
The digit and factorial estimates are direct calculations, and C1455 supplies only a comparison.
I found no missing source input in the reviewed argument.
This review does not independently certify the earlier constructions in full, their external sources or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2684 statement](../../claims/Yin_C_A2684_v1.md#statement) | All hypotheses, uniform quantifiers, injections and consequences. |
| [Finding](#finding) | [C2684 argument](../../claims/Yin_C_A2684_v1.md#argument) | Whole argument including both arithmetic estimates and all direct uses below. |
| [Finding](#finding) | [C2006 statement](../../claims/Yin_C_A2006_v1.md#statement) | Original inverse bound and implication to exact division. |
| [Finding](#finding) | [C2006 columns](../../claims/Yin_C_A2006_v1.md#the-finite-input-columns) | Stage inputs, distinguished rows, term count and denominator in (7). |
| [Finding](#finding) | [C2006 division](../../claims/Yin_C_A2006_v1.md#exact-division-in-the-free-group) | Applicable range of the inverse bound implication. |
| [Finding](#finding) | [C2008 stages](../../claims/Yin_C_A2008_v1.md#restoring-the-input-at-an-interior-stage) | Diagonal factor and pivot denominators in (3) before restriction. |
| [Finding](#finding) | [C1483 paths](../../claims/Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths) | Retention, nonisolation and first path variable. |
| [Finding](#finding) | [C1483 completion](../../claims/Yin_C_A1483_v1.md#completing-degrees-without-changing-the-equations) | Prescribed first pair and fifth coordinate. |
| [Finding](#finding) | [C1483 edge substitution](../../claims/Yin_C_A1483_v1.md#an-edge-replacement-of-prescribed-girth) | Attachment orientation and full inverse column. |
| [Finding](#finding) | [C1484 links](../../claims/Yin_C_A1484_v1.md#short-explicit-edge-replacements) | Invertibility for the actual edge blocks. |
| [Finding](#finding) | [C1484 sizes](../../claims/Yin_C_A1484_v1.md#effect-on-the-whole-list) | Polynomial bounds and application of the replacements. |
| [Finding](#finding) | [C2683 support](../../claims/Yin_C_A2683_v1.md#a-support-bound-after-reduction) | Formula (5) and denominator consequence alone. |
| [Finding](#finding) | [C2537 integer factor](../../claims/Yin_C_A2537_v1.md#reading-the-integer-factor-from-10) | Absolute diagonal entries and repetitions. |
| [Finding](#finding) | [C1108 parameters](../../claims/Yin_C_A1108_v1.md#parameters-and-the-split-weights) | Prime range, grid and index sizes. |
| [Finding](#finding) | [C1108 weights](../../claims/Yin_C_A1108_v1.md#triangles-and-interpolation) | Signed binomial weights. |
| [Finding](#finding) | [C1108 diagonal](../../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) | Placement of the weights and pivot products. |
| [Finding](#finding) | [C1108 repetitions](../../claims/Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) | Common scaling and repeated copies. |
| [Finding](#finding) | [C1455 statement](../../claims/Yin_C_A1455_v1.md#statement) | Comparison only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope of the necessary condition relative to the original lower bounds. |
