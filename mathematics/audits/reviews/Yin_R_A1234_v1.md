---
author: Yin
---

# Small positive singular values in a central amalgam

## Finding

At 2026-12-22T16:57 UTC I independently reviewed for Yin the [initial C1284 v1 proposal](../../claims/Yin_C_A1284_v1.md#decision-initial) registered at 2026-12-22T16:54 UTC.
I was the separate reviewing agent and took no part in proof development.
I read the statement and argument, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope and the necessary mathematical inputs, without proposer discussion, author defenses or prior findings on C1284.
After checking the implications I consulted the independent findings on the supporting results specified below.

The proof establishes (1), the converse, the algebraic variant and both spectral consequences, as well as the common ambient group comparison and the stated torsion-free alternative.
I found no unresolved mathematical step in the selected argument.
The constants and tests may depend on the input matrix.
This review makes no decision on completion of A0006.

### Characters and central components

Quotienting by the identified central subgroup leaves just the free product of the vertex quotients.
The normal form gives the actual vertex inclusions, including a vertex equal to \(H\).
Writing an element as \(h\sigma(y)\), left multiplication by \(\sigma(x)\) changes the central coordinate to \(hc(x,y)\).
Fourier transformation therefore gives the stated multiplier for every countable discrete abelian \(H\), including finite \(H\).
The cocycle identity at inverse pairs gives traciality and the commuting right action makes the identity vector separating.
Haar integration kills every nonidentity central character monomial.
On a vertex the section and vector trace restrict to its own twisted regular law.
Centered alternating monomials have nonempty reduced quotient words, and separate normality extends the vanishing to the generated algebras.
A trivial quotient contributes only scalars.
Bounded transforms and spectral cuts recover the affiliated graphs, supports and relative inverses fiberwise, so positive singular counts integrate with the kernel omitted even for an unbounded test.

The supports in the finite Boolean algebra split each primitive central projection \(p\) into atoms \(e\).
On \(e\) every nonzero restricted coefficient has full support, giving a domain and the indicated fraction field.
Exactly one \(p\) per vertex contains \(e\), and the restriction of \(pC_a\) is a unital map of a field onto \(k_{ae}\), hence injective.
These projections are real indicator functions.
Conjugation preserves all the coefficient rings.
Finite regular expressions over the countable vertex rings form countable sets.
Consequently the evaluations, equalities, nonvanishing denominators and involutions for all the fields and expressions can be imposed on a single conull set.

For a positive measure subset \(D\) of \(p\), write \(r_D\) for the mean fiber rank on \(D\) and \(r_p\) for the ordinary rank divided by \(\tau(p)\) on \(pR_{J_a}\).
Both are normalized Sylvester ranks since the fiber unit on \(p\) is the identity.
For matrices of the same size,
\[
 |r_D(S)-r_D(T)|\le r_D(S-T)
 \le \frac{\tau(p)}{\mu(D)}\sum_{i,j} r_p(S_{ij}-T_{ij}),
\]
where \(\mu\) is Haar probability.
Thus all rank axioms pass by continuity to \(pE_{J_a}\), the closed range of multiplication by \(p\) on the completion.
Its original normalized rank is faithful and complete, and it is simple regular with center \(pC_a\).
C1023 for the identity field extension gives \(r_D=r_p\).
For each matrix, testing the sets on which its fiber rank is strictly higher or lower gives equality almost everywhere.
There are only countably many matrices to check.
This step requires no pointwise representation of the whole completion.
The completion example of C1283 now gives uniqueness over every extension of the specified field \(k_{ae}\).

### The simultaneous comparison

Splitting off a syllable by the unit pivot of C515 decreases the total excess of word lengths over one.
In the resulting stack, summing the first \(q-1\) row blocks into the last cancels the auxiliary inputs.
Substituting \(v_a+Z_a x\) for \(v_a\) in the remaining equations leaves signed identities and the sum, up to permutations.
Every shear and its inverse has a uniform bound because only fixed polynomials in unitaries occur.
The Gram comparison and passage to adjoints in C1275 preserve the direction of the positive mass estimate, also for rectangular matrices.
The identity summands contribute nothing below one.
An empty dimension gives zero positive mass and needs no stack comparison.

On each \(e\) the conull family is nonempty.
The rows over their respective \(pR_{J_a}\) evaluate to the specified bounded rows, with compatible embeddings of \(K_e\) and free vertex algebras.
Thus C1283 gives one finite list for all those characters.
The ring \(A J_a\) is a unital star ring.
The Boolean expressions in \(bb^\dagger\) give \(e\) even if \(e\) itself is absent from \(A\).
For a fraction on \(e\) the denominator has full support there, so its relative inverse realizes the desired inverse on that atom.
This supplies fixed regular expressions for both kinds of tests in C1283.
The graph comparison works for affiliated equation matrices because appending the output coordinates restricts to a bounded coordinate map on the kernel of the equations and retains the entire kernel of the appended system.
Subtracting the common nullity gives the positive count inequality at the same threshold.
In the algebraic case C1283 already returns tests over \(pR_{J_a}\), and \(p\) has a regular expression over \(fJ_a\), so no cut by \(e\) is needed in those expressions.

Integrating each nonnegative test over the whole dual bounds its contribution from \(e\).
There are finitely many atoms, so taking the smallest exponent and enlarging the constants absorbs the shear factor and the finite sum.
Away from zero the input dimension bounds the entire count.
Conversely all vertex central coefficients have the same realization from \(U_H\) in \(U_G\) and belong to \(R_G\).
Thus C516 supplies a single ordinary matrix with threshold \(t/\sqrt{1+t^2}\le t\).
Rational denominators can be cleared with fixed scaling.
For \(p>0\) the integral against \(p x^{p-1}\) is finite near zero by the dimension bound.
At infinity the substitution \(u=\gamma x-\log C\) changes the weight by a bounded factor relative to \(u^{p-1}\).
Power bounds compose with positive exponents and the finite minimum stays positive.

### Ambient and torsion-free cases

Right cosets preserve singular measures and regular operations.
C399 v4 applies to any unital star subring, so the common denominator \(d\) bounds all regular projection traces below by \(1/d\) when nonzero.
Discreteness gives equality with the completion and the minimal principal ideal splitting gives the finite simple decomposition.
Bounded truncations of central affiliated elements commute with the vertex group.
Their square summable Fourier coefficients vanish on every infinite conjugacy class, so the truncations and hence the affiliated elements lie over \(H\).
The compatible embeddings put \(A\) and its support projections in \(R_P\).
These projections commute in \(U_H\) even when \(H\) is noncentral in \(P\).
Splitting into disjoint nonzero pieces yields at most \(d\) pieces, so the Boolean algebra is finite.
The vertex laws persist in \(P\) and C516 gives the ordinary ambient tests.
Finite support reduces arbitrary families to finite subamalgams, with a single vertex handled by inclusion.
Adjoining the finitely many coefficients and their conjugates to the rationals preserves the rank bound on the resulting subfield.
For identical copies, inclusion gives the converse.

Failure of a common rational denominator on torsion-free \(P\) implies a nonintegral rank already on a rational matrix, hence also failure of complex strong Atiyah.
The conditional matrix assertion of C1114 then supplies the finitely generated torsion-free example, since its lower tail \(a x^{-1+10^{-10}}\) at \(e^{-x}\) has divergent integral.
This implication neither locates the matrix on \(P\) nor asserts that the two possibilities exclude one another.
In the proposed finite product quotient the central kernel meets each coordinate trivially and identifies the copies of \(H\).
A finite-order element projects trivially onto every torsion-free vertex quotient.
The remaining central coordinates can all be moved into the exceptional vertex, or any one vertex if there is no exception.
Injectivity and torsion-freeness of that vertex finish the check.

### Source scope

I checked the cited arguments at the interfaces below and used [R982](Yin_R_A0982_v1.md#finding), [R1233](Yin_R_A1233_v1.md#finding) and [R1068](Yin_R_A1068_v1.md#finding) for the unchanged rank extension, free row comparison and conditional matrix results respectively.
The [recorded DW13 v3 normal forms](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop), Proposition 3.7, Corollary 3.9 and Remark 3.13(ii), apply to the tree of injective edge maps without an edge finiteness hypothesis.
The [JZ19 journal inspection](../literature/JZ19/Yin_U001.md#regular-closure-definitions), Sections 3–4, covers relative inversion and generation of the actual regular closure.
I found no unresolved source issue at these uses.
I did not re-audit the underlying external proofs or the entire earlier dependency chains.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1284_v1.md#statement) | All hypotheses, both comparisons, algebraic and integral tests, logarithmic and power consequences, ambient and torsion-free cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1284_v1.md#argument) | Whole proof from the central Fourier decomposition through the finite product quotient. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#comparing-two-projection-lattices) | Actual regular closure, rank completion and matrix trace conventions over the indicated coefficient field. |
| [Finding](#finding) | [C354](../../claims/Yin_C_A0354_v1.md#the-regular-trace-at-a-central-character) | Section representation, group trace and affiliated graphs. |
| [Finding](#finding) | [C541](../../claims/Yin_C_A0541_v1.md#the-representation-and-the-prescribed-intervals) | Twisted trace, freeness, individual laws and spectral cuts. |
| [Finding](#finding) | [C1147](../../claims/Yin_C_A1147_v1.md#group-inclusions-and-changes-of-center) | Normal form and support of central affiliated operators. |
| [Finding](#finding) | [C1023](../../claims/Yin_C_A1023_v1.md#decision-reviewed-all-fields) | Uniqueness on the simple complete component and after extending its center. |
| [Finding](#finding) | [C1283](../../claims/Yin_C_A1283_v1.md#decision-reviewed-uniform-representations) | Completion example, uniform estimate (1), algebraic variant and regular expressions over unital generating rings. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms) | Bounded unit pivot splitting of words. |
| [Finding](#finding) | [C1275](../../claims/Yin_C_A1275_v1.md#elementary-changes-in-a-test) | Both sides of the comparison under bounded shears and identity summands. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Positive singular counts for regular expressions and the single ordinary output test. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Subgroup inclusion, rank denominators for arbitrary unital star subrings and decomposition. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Conditional positive injective integral matrix in the torsion-free class and its divergent logarithmic integral. |
