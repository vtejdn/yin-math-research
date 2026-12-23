---
author: Yin
---

# Integer ranks from torus expansions for torsion-free virtually abelian groups

## Finding

At 2026-12-23T09:41 UTC I completed an independent inspection of [C1389 v1 through its initial decision](../../claims/Yin_C_A1389_v1.md#decision-initial) for Yin.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed proposal, access to its mathematical prerequisites and the applicable rules, with no development dialogue, author defense or prior verdict on the proposal.
I checked the full statement and argument, including the applications, and found no gap.

### The two field constructions

For each finite input, adjoining the factor set of the coset representatives and taking the finite orbit of the lattice generators gives a subgroup with the full quotient.
This justifies finite rank reduction by subgroup inclusion.
The trivial lattice forces the group to be trivial.
In the induction of C1369 the new initial ring has full support for every nonzero element by successive one-variable uniqueness.
Its restrictions to translated circles are continuous in the translation and lie in the annular field.
One can therefore still choose a torsion translate where the denominator survives.
In the shortest partial relation the last-direction factors are independent over the preceding field, since a global relation would shorten the sum.
Subtracting small torsion translates trivial on the last cyclic subgroup shows that the normalized coefficients are fixed by a dense subgroup of its annihilator.
The intersection argument therefore applies even for the first direction.
Using all of \(F\) here avoids imposing rotation stability on \(D\).

For (3) the line test precedes passage to fractions.
The forward implication uses continuity in measure in the translating parameter and detection of a nonzero lowest form on the integer lattice outside finitely many hyperplanes.
In the reverse implication each fixed nonzero Fourier frequency restricts nontrivially to the lines \((1,N,\ldots,N^{d-1})\) for all sufficiently large \(N\).
For each of the finitely many measurable factors the input then has exactly Haar distribution, so the exceptional sets in bounded continuous approximation have a uniform union bound.
This transfers convergence to the truncated absolute value without any independence assumption on those factors.
Thus measurable equality and formal equality agree, including for nonprimitive directions.

### The character and the transverse variables

The right action by \(v^{-1}\) gives the asserted left semilinear action, with \(a\in A\) acting by \(e^{-x_a}\).
The invariant denominator product preserves intertwining and rank, and the factors \(a-1\) clear each negative Laurent order before truncation.
In the full Koszul homology the variable ideal acts trivially, so the action factors through \(G\).
Adjoining a fixed complement \(w\) pairs the cokernel on \(H_i\) with the kernel on \(H_{i-1}\) of multiplication by \(s\).
The torsion traces cancel by exactness, while a basis modulo \(s\) lifts to a basis of the torsion-free quotient by the determinant argument and division of relations by their common power of \(s\).
This gives precisely the constant term in (6).
At the identity a surviving minor of order \(r>0\) makes the localized image free, and the transverse coordinates remain a regular sequence there.
This gives \(\chi(1)=r\), which is immediate for the zero image.

For (7), with \(k\) fixed, Artin–Rees puts the deep cycles inside \(I Z_i(Y;L_k)\), hence inside the boundaries by the exterior homotopy.
Taking \(k=0\) first gives injection into the homology for \(M_j\).
Then taking \(k=j\) kills the connecting map on the image from \(M_l\), which proves exactly the claimed image equality by naturality.
This works even when every minor of order \(r\) vanishes along the line.
After inverting \(s\), the two truncations and their transition admit finite matrix descriptions over \(\psi(D)\) extended to \(\mathbb C((s))\).
Directions with \(\lambda(a)=0\) give constant transverse coefficients, while those with \(\lambda(a)\ne0\) use the derivative and substitution hypotheses in (1).
The transverse derivatives of holomorphic coefficients restrict to annular functions.
The fixed complement keeps the action linear over the line field.
Consequently kernels, quotients and the image in (7) descend with their operators.
For \(Y=0\) every positive truncation already gives \(M\).

If \(a=v^m\) belonged to \(mPA\), the corresponding change of lift would produce nonidentity torsion.
Thus an integral coordinate on \(PA\) detects \(a\) modulo \(m\), with no primitivity requirement on \(\lambda\).
The descended operator has \(m\)-th power \(z^{-\lambda(a)}I\).
After power pullback its trace is a constant multiple of \(z^{-\lambda(a)}\) and is invariant under every \(m\)-th root rotation in the ambient measurable algebra.
The choice of \(\lambda\) forces zero.
Character averaging now gives \(r/q\) integral, with the factor \(q\) in (4) from the summed coset trace.
For a nonzero scalar this forces bijective left multiplication on the finite right coefficient space and hence division.

### Extensions, applications and sources

Conjugating a field basis separately in each coset gives the asserted free right module of rank \(b\).
Restriction of scalars multiplies the coset rank by \(b\), so coprimality with \(q\) suffices for every finite list.
Agreement on an arc identifies a member of \(F\) uniquely, so the product, quotient and chain rules give the germ field and (1).
For an algebraic meromorphic germ, separability and implicit differentiation express every iterate of \(z\,d/dz\) in the field generated by that element over \(\mathcal M\).
For the enlarged fields in C1386 I checked the [initial projection estimate](../../claims/Yin_C_A1162_v1.md#statement) with the [hyperbolic embedding and trace lattice](../../claims/Yin_C_A1366_v1.md#denominators), preservation under the inclusions used in the [two inductions](../../claims/Yin_C_A1367_v1.md#the-induction-and-the-one-coefficient-to-be-inserted), and the [rational-line construction](../../claims/Yin_C_A1368_v1.md#one-field-on-the-rational-line).
For the radical application, winding and power substitution handle divisible orders, and positivity of \(xx^*\) forces even orders in the square-root step.
Common eigenvectors therefore have odd powers in \(\mathcal M\).
Their directional values and the finitely many required conjugates under \(G\) generate a field of odd degree over \(K_A\) by the minimal-polynomial constant term argument.
In the Klein bottle case the matrix of \(t-u\) has determinant zero and lower left entry one, contradicting integrality after division by two.
The proof leaves the existence of (1) on the full cyclic fields open.

I checked Artin–Rees directly in the cited chapter, Lemma 51.2 on p. 121, for finite modules and an arbitrary ideal of a Noetherian ring.
The recorded Linnell statements apply with trivial free kernel and finite-subgroup bound one and serve as the ordinary group ring comparison.
I found no missing source at the cited interfaces.
This review uses the established prerequisite results at their indicated scopes and makes no separate assessment of the other vertex conclusions of C1386 or of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1389 v1 statement](../../claims/Yin_C_A1389_v1.md#statement) | All group and field hypotheses, integral ranks, division, extensions and cyclic applications. |
| [Finding](#finding) | [C1389 v1 argument](../../claims/Yin_C_A1389_v1.md#argument) | Whole proof through (1)–(7), the extension and germ arguments and the norm exclusion. |
| [Finding](#finding) | [C1369 v1](../../claims/Yin_C_A1369_v1.md#decision-reviewed-abelian-directions) | Cyclic hypotheses, translated subtorus identities and minimal partial relations with the new initial ring. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Subgroup inclusion, affiliated coset representation and the summed trace factor. |
| [Finding](#finding) | [C1184 v1](../../claims/Yin_C_A1184_v1.md#a-scalar-test-over-a-complete-local-ring) | Formal Noetherianity and lifting generators by the determinant argument. |
| [Finding](#finding) | [C1182 v1](../../claims/Yin_C_A1182_v1.md#exactness-in-formal-variables-with-flat-coefficients) | Graded proof of (5) for the cycle submodule of the ambient finite free module. |
| [Finding](#finding) | [The26b](../literature/The26b/readme.md#yin-on-artinian-quotients) | Lemma 51.2 and application to the transverse ideal. |
| [Finding](#finding) | [C1386 v1 initial input](../../claims/Yin_C_A1386_v1.md#decision-initial) | Enlargement and odd-power generators used in C1389. |
| [Finding](#finding) | [C1386 v1 statement](../../claims/Yin_C_A1386_v1.md#statement) | Inclusions (1), cyclic field hypotheses, radical implication (2) and abelian Galois generators. |
| [Finding](#finding) | [C1386 v1 argument](../../claims/Yin_C_A1386_v1.md#argument) | Initial rank bound, cyclic induction and descent, winding, conjugation and simultaneous eigenvectors at those uses. |
| [Finding](#finding) | [C1382 v1](../../claims/Yin_C_A1382_v1.md#decision-reviewed-directional-norm) | A Klein bottle norm solution gives a scalar of rank one half. |
| [Finding](#finding) | [Lin93](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) | Applicability of the recorded Theorems 1.3 and 1.5 to the group ring. |
