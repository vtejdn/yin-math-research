---
author: Yin
---

# Independent review of the cubic graph with an invertible determinant and cofactor

## Finding

At 2027-01-01T20:36 UTC a separate agent for Yin, uninvolved in development, independently checked the full [statement](../../claims/Yin_C_A2954_v1.md#statement) and [argument](../../claims/Yin_C_A2954_v1.md#argument) of C2954 v1.
The initial review used the fixed proof and its introductory comparisons, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the cited mathematical passages and the source page identified below.
No prior findings, development discussion or author defense were consulted.
The argument establishes all assertions for every integer \(g\ge4\).
This is a finite construction for use in the Task and decides neither the individual nor the uniform determinant question.

### Construction and girth

For the [two domains in C2856](../../claims/Yin_C_A2856_v1.md#size-of-the-exceptional-summand), each nonzero power of the upper shear sends \(|a|<|b|\) strictly into \(|a|>|b|\), and the lower shear reverses these roles.
After cyclic reduction a mixed word can start with an upper power and end with a lower power, so it sends \((1,0)\) to a vector with nonzero second coordinate.
Pure powers are nonidentity directly.
The row sum bound on each generator and inverse gives the entry bound \(3^g+1\) for the difference from the identity.
The chosen modulus preserves nonidentity, including for every positive power of \(A\) up to \(g\).
The successive kernels consist of matrices \(I+2^i X\) with multiplication given by addition of \(X\) modulo two, as in [C1484](../../claims/Yin_C_A1484_v1.md#short-explicit-edge-replacements).
Thus \(h\) is a power of two greater than \(g\), and \(2^j\le2(3^g+1)\le3^{g+1}\) gives the stated bound on \(64h^3\).

The two forward incidences are distinct by the cyclic coordinate, remain distinct after the row permutation and lie off the diagonal layer.
With the identity permutation, contracting the matching leaves a unique step with each oriented label at every vertex.
Cancellation would repeat an edge of the original cycle, and a cycle cannot use only matching edges.
The reversed product of the labels must fix the initial \(P\)-coordinate by left translation, ruling out cycles of length at most \(g\).
Undoing the transposition on the two rows exchanges the ends of two matching edges whose endpoint sets are at cyclic distance \(n/4>g\).
A cycle containing a new edge either uses an old path between those sets or uses both new edges and two paths avoiding the old edges between their respective endpoints.
Each such detour has length at least \(g-1\).
The identity sheet is fixed, so the specified \(A\)-edge is present in both choices.

### Determinants and congruences

Eliminating layers \(1,\ldots,n-1\) contributes \(z^{(n-1)d}\), exactly canceled by the scalar \(z^{1-n}\) in the remaining \(d\)-dimensional block.
Since \(n\) is even the last substitution has negative sign, and deleting \(ee^*A\) changes \(YI-\sigma F\) by \(+e\lambda\).
The determinant before deletion minus the one after deletion is the cofactor at the deleted position, giving the minus sign in \(H\).
Only the all-\(A\) term of \(AT^{n-1}\) returns to cyclic coordinate zero, and \(A^n=1\).
Thus \(\lambda e=1\), giving leading coefficients \(1,-1\) in (3).

The [central involution argument in C2664](../../claims/Yin_C_A2664_v1.md#preserving-a-nonzero-annihilator) puts \(J^{h/2}\) in a square-zero ideal for \(h>1\), by induction from the trivial group.
It follows that \(C^h\) has even coefficients and \(C^{2h}=0\) modulo four before imposing the cyclic relation.
The central scalar \(1+t\) permits the binomial expansion, and \(0<i<2h\) gives \(v_2(i)\le v_2(h)\), so the mixed terms vanish modulo four.
Squaring the reduction of \((1+t)^{n/2}\) lifted by an even error gives (4).
The left factor \(1+BA^{-1}t\) converts \(R\) to \(F\), so its geometric inverse through degree \(n-1\) gives the displayed coefficients of \(R\) in the correct order.
The row entries at \(v,w\) use inverse cyclic coordinates \(n/2,n/4\).
Since \((BA^{-1})^{n/4}=1\), they give \(3,1\) modulo four, with periodicity modulo two as in (5).

Consequently \(\lambda\sigma F\equiv2\lambda(I+v)\equiv0\pmod4\) for either choice.
The two values on \(e\) differ by \(4\) modulo eight since the two differences in the swap formula are both \(2\) modulo four.
For the choice giving \(4\), the inverse expansion at \(Y=\pm1\) terminates after the linear term when multiplied by \(\lambda\) modulo eight, as \(F\) is even.
The determinant denominator is odd, and the two ratio residues \(6,4\) exclude both signs.
Any unit-circle root has a monic integral minimal polynomial proportional to its reciprocal, hence with constant term \(\pm1\).
Its reduction retains the degree and is coprime to \(Y\).
The reductions of \(H,Q\) therefore leave no possibility for \(H\) and only the excluded linear case for \(Q\).

### Restriction and estimates

The matching balances each component before deletion.
Ordering by component factors both the determinant and the cofactor up to sign, so each desired leading coefficient divides a unit and neither polynomial can vanish on the circle.
A bridge would give a component with just one degree deficit, contradicting divisibility of the difference of the two cubic degree totals by three.
Adding the deleted edge to a shortest remaining path verifies the distance bound.

After either polynomial is made monic, the determinant expansion bounds the sum of the absolute values of its coefficients by \(3^l\).
The [one-variable mean in C2426](../../claims/Yin_C_A2426_v1.md#logarithms-on-the-translates) applied to each linear factor gives \(M\le3^l\) with normalized angular measure.
The lowest nonzero coefficient in the symmetric product with parameter \(u\) omits exactly the reciprocal pairs and has modulus at least one.
A conjugation permutation selects \(b\) distinct ordered index pairs even with repeated roots, and none is omitted.
Bounding the remaining factors by the product of the two root maxima times two gives \(2^{b^2}M^{2b}\), and the denominator from the conjugate pairs costs at most \(2^bM\).
Since \(b\le l\), the resulting exponent is at most \((2+3\log_2 3)l^2<7l^2\).
Absolute row and column sums bound \(\|D(z)\|\) by three, so the inverse norm is at most \(3^{l-1}/|q(z)|\).
Each ratio costs at most \(3^l 2^{7l^2}\), within (2).
Continuous functional calculus for a unitary \(U\) preserves the inverse identities and uniform bounds, including those for the entry \(p(U)q(U)^{-1}\) and its inverse.
All selections use finite group operations, residue tests and component extraction.

### Source scope

[Mor15, printed p. 76, PDF p. 92](../../literature/pdf/Mor15.pdf#page=92), Exercises 4 and 5, gives the two-domain criterion and the indicated Sanov matrices.
The local argument supplies freeness directly and uses no finite-index conclusion.
The introductory comparisons match C1484's numerical inverse entry and [C2930's two primitive polynomials](../../claims/Yin_C_A2930_v1.md#a-last-replacement-with-two-primitive-polynomials), including the use of the [edge deletion in C1483](../../claims/Yin_C_A1483_v1.md#an-edge-replacement-of-prescribed-girth).
These comparisons supply no premise for the new circle estimate.
I found no missing source input in the reviewed proof.
The upstream checks cover the passages used here, without a separate verdict on the full upstream Claims or the source exercises.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2954 v1 statement](../../claims/Yin_C_A2954_v1.md#statement) | All graph, polynomial, uniform bound and unitary assertions for every integer \(g\ge4\). |
| [Finding](#finding) | [C2954 v1 argument](../../claims/Yin_C_A2954_v1.md#argument) | Full construction, deletion, two congruences, permutation choice, component restriction, inverse estimates and cited inputs. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope with both lower-bound questions only. |
