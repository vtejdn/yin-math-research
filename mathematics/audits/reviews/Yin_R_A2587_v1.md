---
author: Yin
---

# Independent review of the trajectory height and spectral estimates in C2607

## Finding

At 2026-12-30T20:52 UTC I independently reviewed the full statement and argument of Yin_C_A2607_v1 as an isolated agent for Yin.
I had no role in the proof development.
I received the fixed mathematics, the specified direct inputs and source passages, and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), without prior project review findings, development discussion or author defenses.
I find the proof valid for every stated height under \(D(G)\), with the summed matrix trace.
The result leaves the determinant questions for arbitrary torsion-free groups open.

**Trajectories and atoms.**
By [C676, condition 2 and (3)](../../claims/Yin_C_A0676_v1.md#statement), extending either trajectory constraint by free coordinates costs zero extra height.
Their intersection identifies the common time \(m\), so dropping the nonnegative height of their sum gives subadditivity with \(H(W_0)=0\).
Division with bounded remainder gives (1).
Real conjugation preserves the relative inverse by uniqueness on the supports.
The [affiliated graph construction in C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) uses rational equations and coordinate selectors here.
On adding \(C_2-\lambda C_1\) to the equations, the image of \(C_1\) is precisely the eigenspace on affiliated columns, even with nonunique witnesses.
Its dimension is the increase in rank on appending \(C_1\).
Both stacks meet [C476, part 2](../../claims/Yin_C_A0476_v1.md#statement) over \(\mathbb Q(\lambda)\) without conjugating the parameter.
An embedding taking a transcendental parameter outside the circle rules out its positive mass, and the same ranks give full algebraic orbits with equal weights.

**The two logarithmic bounds.**
The trajectory column has Gram matrix \((n+1)I\).
Thus the row on \(W_n\) has omitted logarithm \(\mathcal P(B(U))-\operatorname{rk}B(U)\log(n+1)/2\).
The finite lower bound in (7) and bounded positive part give absolute integrability off the zeros, even when the positive singular measure is empty.
For \(B=P^j\) the omitted integral scales exactly by \(j\) by normality.
For \(B=FP^j\), faithfulness removes all residual zero sets of mass zero, leaving precisely the trajectory kernel on \(\ker F(U)\).
This invariant regular subspace satisfies [C2294 (7)](../../claims/Yin_C_A2294_v1.md#the-graph-bound-over-the-rationals) with distinct factors and their full spectral dimensions.
For fixed \(S\) the bounded error and the integral of \(\log|F|\) off \(S\) disappear after division by \(j\).
Since \(n/j\to\deg P\), the integral of \(\log|P|\) outside \(S\) is at least \((A_S-\gamma)\deg P\), where \(A_S\) is the partial height sum.
Taking \(P=z\) first controls the increasing sums, and absolute integrability allows exhaustion for each other nonconstant \(P\).
Empty \(S\) uses \(F=1\), and every nonzero integer constant satisfies \(\log|P|\ge0\).

**Energy and source applicability.**
For \(M>0\), the substitution doubles the degree and the continuous integral includes every zero, giving the deficit \(b=2(\gamma-A)/M\) per degree.
The circle mean gives the compensating law potential \(-L\) throughout its interval and at most \(-L\) elsewhere.
The normalized mixture therefore passes every integer polynomial test, including when \(b=0\).
I accept [Smith, arXiv v2, Proposition 5.7](../../literature/pdf/Smi24--arxiv-v2.pdf#page=35) at the [identified edition](../literature/Smi24/readme.md#yin).
I checked pp. 4–5, 17 and 33–36, including the negative logarithm convention and the passage from Hölder probabilities by convolution, vanishing correction and lower semicontinuity.
The strict capacity condition in Theorem 1.5 imposes no restriction here.
I did not reprove the underlying polynomial norm or potential estimates.
The kernel is bounded below on each compact square, so the mixture energy expands even before finiteness is known, giving \(I(\sigma)\le 2b+b^2/L\).
The two circle terms in \(M^2 I(\sigma)\) are equal by conjugation symmetry, hence each is finite and at most \(M^2 b\) on letting \(L\to\infty\).
The [radial bounds in C2606](../../claims/Yin_C_A2606_v1.md#the-signed-logarithmic-comparison) now permit dominated convergence, yielding (2).
The close-pair bound is independent of the center and integrates to this energy plus \(M^2\log 2\), proving (4).
For \(M=0\) the continuous terms vanish.

**Zero cost and powers.**
Vanishing nonconstant Fourier coefficients determine Haar measure up to mass.
I checked [Boyd, p. 129](../../literature/pdf/Boy78--kronecker.pdf#page=1) and [Hungerford, V.8.3(i), pp. 299–300](../../literature/pdf/Hun74.pdf#page=325).
Height zero gives a monic polynomial with nonzero constant term and every root of modulus one, so the finite list of power polynomials forces roots of unity.
Cyclotomic irreducibility over the rationals identifies the entire primitive orbit.
These sources cover the stated uses.
The [comparison law argument in C2606](../../claims/Yin_C_A2606_v1.md#the-comparison-measure) uses only this mixture for the matrix sign and (5).
The lowest nonzero determinant coefficient handles singular fibers, a maximal minor handles Haar measure, and the primitive arc count is uniform since contributing orders satisfy \(q\ge4/\delta\) after omitting order one.
Bounded positive logarithms justify countable mixing.
For (6) the integral column contributes exactly \(k\log(D_n\sqrt{n+1})\).
The running maximum of sublinear lengths is sublinear by splitting off any fixed finite prefix.
Clearing each letter therefore suffices on \(G\) by uniqueness of the group coefficients, even for words in an overgroup.
Commuting the factors across each other contributes \(a^2\) copies of the central commutator and the remainder costs at most \(2a\) more copies.
No determinant estimate on the overgroup or a direct power enters.
I checked the cited project inputs at these interfaces without recursively auditing their dependencies.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2607_v1.md#statement) | All hypotheses, quantifiers, normalizations, inequalities (1)–(6) and consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2607_v1.md#argument) | Whole proof, including (7)–(8), limits, degenerate cases and the direct input uses specified above. |
