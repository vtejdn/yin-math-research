---
author: Yin
---

# Central detection of a polynomial kernel and the finite atom test

## Finding

At 2026-12-20T07:59 UTC I independently reviewed the full statement and argument in the [initial decision](../../claims/Yin_C_A0898_v1.md#decision-initial) of 20 December 2026.
I was a separate agent with no role in developing the proof.
I read the claim, then the cited inputs at their uses and the relevant scope of the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract).
I received no earlier verdict, development discussion or defense of the argument.
The full mathematical claim holds under its stated hypotheses.
It assumes a given division subring and a commuting variable, so it leaves the general division and spectral questions of A0009 open.

### From the simple module to the degree

An intermediate left ideal \(Rf\subseteq Rg\subseteq R\) gives \(f=hg\), so irreducibility forces one inclusion to be an equality.
Left remainders give \(\dim_D({}_D V)=n\).
For \(K=\operatorname{End}_R(V)^{\mathrm{op}}\), the operation \(v\cdot\alpha=\alpha(v)\) gives \((v\cdot\alpha)\cdot\beta=\beta(\alpha(v))=v\cdot(\alpha\beta)\).
Any nonzero simple quotient of \(V^l/Ry\) would receive an isomorphism from a coordinate copy of \(V\), hence yield a nonzero row of endomorphisms killing \(y\).
This contradicts independence on the right, and finite left dimension guarantees such a quotient whenever \(Ry\) is proper.
Since \(t\) commutes with the left coefficients, the first failure of span growth would give a stable span.
Thus the first \(nl\) rows span all of \(V^l\).

Evaluation is a ring map because \(x\) commutes with \(D\).
For \(b_j\in PU\), every representative change \(Y_j\mapsto Y_j+h_j f\) contributes \(h_j(x)f(x)b_j=0\).
The vanishing of the output therefore passes to the left span of the rows, including each coordinate unit.
This proves injectivity and gives \(la\le1\) by the dimension calculation below.
Positive \(a\) excludes arbitrarily long independent tuples.

For \(m=\dim_K(V_K)\), prescribing the outputs on a basis identifies the action quotient \(R/J\) with \(M_m(K)\) and its left \(D\)-space with \(V^m\).
The latter identification uses left multiplication on the outputs, with no centrality assumption on \(D\) in the matrix ring.
The ideal \((t)\) rules out \(J=0\) by simplicity of the quotient.
Division gives a unique least-degree monic generator \(p\) of \(J\), and commutation with constants follows because the commutators lose their leading term.
A nontrivial central factorization would give two nonzero elements of the center of \(M_m(K)\) with zero product, impossible in a field.
Acting on \(\overline{1}\) gives \(J\subseteq Rf\), and remainders modulo \(p\) now give \(\deg p=nm\).

### Dimensions on affiliated columns

I checked the use of [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) for arbitrary affiliated matrices.
With the [relative inverse convention](../literature/JZ19/Yin_U001.md#regular-closure-definitions), polar decomposition gives the column kernel and image as the ranges of \(I-X^\dagger X\) and \(XX^\dagger\).
The two supports \(X^\dagger X\) and \(XX^\dagger\) have equal summed trace through the polar partial isometry.
For a map from a projection summand, extend by zero on the complement, so injectivity on that summand makes its projection the initial support.
This gives dimension invariance under isomorphism and additivity for internal direct sums by applying it to the addition map from the external sum.
An idempotent image has the same column range as its final support projection, even for an idempotent that is not self-adjoint.

The containment \(PU\subseteq QU\) follows from \(p\in Rf\).
For \(z\in QU\) and \(r\in R\), \(p(x)r(x)z=r(x)p(x)z=0\), so \(QU\) carries a unital \(R/J\)-action by right \(U\)-linear maps.
This needs no reducing projection for \(D\).
Every endomorphism over \(K\) killing \(\overline{1}\) lifts to \(Rf\) and kills the kernel of the image of \(f\).
Such endomorphisms separate every vector outside \(\overline{1}K\) from that line, which \(f\) kills.
The corresponding diagonal form, including the zero map for \(m=1\), thus has kernel on \(QU\) isomorphic to a single diagonal summand.
The matrix units identify all \(m\) summands, and the original restricted kernel is exactly \(PU\).
Hence \(\tau(Q)=m\tau(P)\).

### Units, fractions and atoms

Faithfulness detects zero kernel and finiteness makes a full initial support imply full final support.
The relative inverse then gives a unit.
Left normalization preserves each factor's kernel, so factorization and (1) prove the asserted equivalence.
For two nonzero polynomials of degrees at most \(d\), the common left multiple calculation of [C783](../../claims/Yin_C_A0783_v1.md#traces-and-scalar-specializations) has source dimension \(2(d+1)\) and target dimension \(2d+1\) using multipliers of degree at most \(d\).
The right calculation uses right coefficients, and the leading terms rule out zero divisors.
This verifies the Ore conditions.
As in [C96](../../claims/Yin_C_A0096_v1.md#finite-coefficient-extensions-inside-the-affiliated-algebra), common denominators give well-defined evaluation of fractions, and nonzero numerators and denominators evaluate to units, ensuring injectivity.

For \(f=t-b\), the identity \(td-db=d(t-b)\) gives the row entries in the stated order.
A central polynomial acts by right multiplication by its value at \(b\), so \(p\) is minimal and \(n=1\) gives the degree bound.
If \(F\) consists of scalars, positive nullity forces the scalar \(p(\lambda I)\) to vanish, giving algebraicity of \(\lambda\) and \(a=1/\deg p\).
On the eigenmodule the outputs factor through one copy of \(U\) via the column \((\lambda^i)_i\), giving nullity at least \(la-1\).
For \(la>1\) this precludes an inverse over \(D\), which would also act on affiliated columns.
For transcendental \(b\), any nonzero annihilator would again have a central monic generator.
Finite right dimension would force such an annihilator by the basis argument alone, independently of any positive trace assumption.
Arbitrarily long independent tuples therefore exist, and their first \(l\) rows span the left \(D\)-space of rows of length \(l\), which proves invertibility.

### Source scope

I checked [JL20](../literature/JL20/readme.md#yin), arXiv:2012.15844v1, Propositions 4.2 on pp. 17–18 and 5.9 on p. 26, against the cited comparison.
The uniqueness theorem concerns simple left Noetherian rings, and the restriction bijection applies to the simple Artinian coefficient ring \(D\) and ordinary central variable.
Neither proof is required here.
I did not audit the external classification.
The finite tuple argument proves the needed case of the Jacobson density theorem directly.
Its precise attribution remained to be checked separately at the reviewed revision, with no outstanding mathematical premise.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0898_v1.md#statement) | All hypotheses, central annihilator, degree and trace identities, units, fraction embedding and both matrix assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0898_v1.md#argument) | Whole proof including right independence, left dimension, column injection, invariant kernel summands, fraction operations and linear specialization. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Relative inverses, affiliated column ranges and trace dimensions at the kernel and image steps. |
| [Finding](#finding) | [C783](../../claims/Yin_C_A0783_v1.md#traces-and-scalar-specializations) | Common multiples on both sides by the degree count. |
| [Finding](#finding) | [C96](../../claims/Yin_C_A0096_v1.md#finite-coefficient-extensions-inside-the-affiliated-algebra) | Embedding Ore fractions when the denominators are affiliated units. |
| [Finding](#finding) | [JL20](../literature/JL20/readme.md#yin) | Statements of Propositions 4.2 and 5.9 for comparison. |
