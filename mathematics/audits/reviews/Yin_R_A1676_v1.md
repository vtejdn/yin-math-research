---
author: Yin
---

# Independent review of the polynomial separation of periodic and nonperiodic words

## Finding

At 2026-12-24T16:54 UTC I found the full [C1716 argument](../../claims/Yin_C_A1716_v1.md#argument) valid conditional on the specified inputs from C1715.
I reviewed the [initial submission](../../claims/Yin_C_A1716_v1.md#decision-initial) dated 2026-12-24T16:53 UTC as a separate agent with no role in developing the proof.
I read the submission and then the invoked C1715 interfaces in isolation from development discussions, defenses and previous findings.
This review leaves the proof of C1715 and any application to a larger goal outside its scope.

### Polynomial changes and paths

The two outer diagonal sums have zero \(n\)-th powers because each coefficient of degree \(n\) vanishes.
In the upper triangular flag basis, eliminating the first and last diagonal blocks of the pencil by their finite inverses and block shears leaves the middle block unchanged.
The same argument applies to the kernel of the addition map \(\pi\), which is onto by iterating the spanning property of the letter images.
Indeed, after \(s\) steps with product \(B_v\) there is at most one possible output summand, the copy for \(v\).
Addition is injective there, so \(\pi B_v=D_v\pi\) forces \(B_v\ker\pi=0\).
This verifies both stabilizations over the free polynomial ring.

For a fixed starting window \(w\), each next letter specifies at most one edge.
The successive restrictions compose to \(D_{i_l}\cdots D_{i_1}\) on \(\operatorname{im}D_w\).
This restricted map is nonzero precisely when \(D_{i_l\cdots i_1 w}\ne0\).
In the converse direction nonvanishing ensures that every required intermediate window occurs, since it is a factor of the extended word.
Thus the order of the letters in the matrix product agrees with prepending letters in the walk, and every nonzero path product admits a two-sided extension.

### Cycles and crossings

An unmarked vertex follows a single periodic pattern by the \(L-1\) overlap test.
For its period \(p\le n\), the inequality \(s>2L>np\) supplies \(n\) full repeats of the initial period word.
The corresponding matrix cannot be nilpotent on a space of dimension at most \(n\), so every positive power is nonzero and the periodic extension belongs to \(X\).
Overlap on \(s-1\) letters forces the phase of each adjacent periodic vertex.
Conversely the periodic extensions supply every edge of their cycles, with distinct positions indexed by phases modulo the least period.

For first and last marked starts \(a,b\), the union of affected starts is \([a+L-s,b]\), since \(b-a\le P<s-L\).
Hence \(H=P+s-L+1\) bounds the number of consecutive affected vertices.
Writing the full labeled matrix in periodic and nonperiodic order as
\[
     \begin{pmatrix} C & U \\ V & N \end{pmatrix},
\]
we have \(N^H=0\), since a nonzero path of \(H\) steps in this block would visit \(H+1\) affected starts.
Block elimination gives \(I-C-\sum_{j=0}^{H-1}UN^jV\) in precisely this multiplication order.
Every nonzero path in the sum traverses the whole interval between its two adjacent periodic windows.
Those windows fix both outward periodic extensions, and the sliding windows of the path fix the intervening letters.
Thus the path determines one shift orbit, and each nonperiodic orbit supplies a unique such path with nonzero product.
This counts the terms before any substitution of labels.

### Separation and limits

Two crossings joined by periodic steps would give two separated intervals of affected starts if their product were nonzero.
Even without an intervening step, the shared periodic vertex separates the crossings.
Consequently each crossing kills the entire span generated at its source by preceding crossings and periodic continuations, including continuations of that same crossing.
Its range lies in the target span, and each periodic edge preserves the family of spans.
Ordering these spaces before their complements therefore gives exactly the two diagonal cycle sums and the asserted support for \(Y\) and each \(E_\alpha\).

If \(X\) is empty then the spanning property forces the quotient to vanish, giving the empty stabilized form.
For \(m=0\) the generated spans are zero and the remaining pencil consists of the periodic cycles alone.
The explicit length bound permits finite window enumeration, and the subspace iteration terminates because each strict enlargement increases total dimension.
All these operations and the changes of bases use rational arithmetic for rational input.
For unitary labels the norm of each change of basis or shear is bounded by the sum of its coefficient matrix norms.
The same estimate applies to every polynomial inverse used in the elimination.

**Source coverage.**
The [C1715 input](../../claims/Yin_C_A1715_v1.md#decision-initial) supplies the required quotient, occurrence criterion, periodicity and effective mark bounds under the stated growth and finiteness hypotheses.
Its finite-orbit slope formula also matches the introductory count.
The remaining steps are direct matrix and word calculations.
I found no missing external theorem or attribution in the reviewed deduction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1716 statement](../../claims/Yin_C_A1716_v1.md#statement) | All hypotheses and conclusions of (1), including zero dimensions, the empty language and effective construction. |
| [Finding](#finding) | [C1716 argument](../../claims/Yin_C_A1716_v1.md#argument) | Complete polynomial equivalence, path count, invariant subspaces, rational operations and uniform bounds on unitary substitutions. |
| [Finding](#finding) | [C1715 initial decision](../../claims/Yin_C_A1715_v1.md#decision-initial) | Conditional use of the quotient and language, periodic tails, marking rule, diameter bound and finite-orbit count. |
