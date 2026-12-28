---
author: Yin
---

# Independent review of positive power traces and divisibility in C2207

## Finding

On 2026-12-28T14:48 UTC I independently checked the full statement and argument of [C2207 v1, initial decision](../../claims/Yin_C_A2207_v1.md#decision-initial) for Yin.
I worked in an isolated agent context with no role in developing the proof.
I read the fixed proposal and the necessary mathematical inputs without development discussion, author defenses or prior review findings.
The argument establishes the stated conclusions.

### The unitary and the spectral measures

The [slot construction and two-dimensional calculation](../../claims/Yin_C_A2206_v1.md#two-partitions-of-the-same-coordinates) apply with multiplicity counted before cancellation.
The bound \(\|B\|\le3/4\) permits the two isometries there, and both kernel spaces have trace \(\nu(A)\).
The complement contributes \(6k\) at singular value one in (6), even for \(A=0\).
The initial involution has size \(16k\) and denominator dividing eight.
The three Walsh steps double both bounds at each step, giving denominator dividing \(64^2\) for the product and \(4096^l\) for its \(l\)-th power.
Each halved difference has off-diagonal factors \((1-z_i^{\mp1})/2\) times the same selfadjoint block.
Squaring therefore duplicates the previous square with factor \(b_i^2\), giving sixteen copies in (7).
Functional calculus and integration in the four central variables yield exactly (8).
Conjugation to the adjoint makes the full trace real.

### Positivity, strict order and size

The substitution in \(f\) gives the stated factor \(2/\pi^2\).
Mixing at a positive argument \(v\) recovers \(f(1-)+\int_v^1-f'(t)\,dt=f(v)\), so integration gives total mass one.
After \(t=v^2w\) the upper estimate for the mixing density uses the integrable majorant \(O(w^{-1/2}(1+w)^{-3/2})\).
The restriction \(0<w<1/2\) gives a uniform positive lower bound.

I checked both derivatives of the transformed density.
The bracket in \(g''\), multiplied by \(\sin^2 x\), lies between \(1-\sin x+3\sin^2 x\) and \(3\).
The jump of the slope contributes the nonnegative mass \(\cos^2(a)/r^2\), zero when \(r=1\).
The singularity at zero causes no interchange problem since the triangle representation gives \(\int y^2\,d\sigma(y)/2=\int g=1\).
The cosine integral of each triangle is \(\sin^2(ly)/(2l^2)\).
For integer \(m\ge2\) the \(m\) phases for the sine quotient cannot all agree when \(\sin(ly)\ne0\).
The interior density is positive, so averaging gives both strict inequalities.
The short interval in the proof gives a lower bound proportional to \(\min(1,1/(lr))\).
For \(lr>1\) splitting the upper estimate at \(1/l\) gives order at most \(1/(lr)\), including the smaller endpoint contribution.
The two mixing atoms obey the same upper comparison by coordinatewise decrease.
Integrating \(\log(1+t)/t\) above one then gives the squared logarithm in (9).

### Limits and omitted zeros

The scalar order lifts through \(|X|\), with equality at zero and strict trace decrease from the complement.
Bounded convergence leaves \(16\cdot2\nu(A)\), also the kernel dimension since \(b>0\) almost surely.
The dyadic tail after \(J\) contributes at most \(O_\eta((1+J)^{\eta-1})\) by geometric decay, for either sign of \(\eta-1\).
The initial segment gives order \((1+J)^\eta\), and the complement supplies the \(k\) term after integration.
The bounds use effective constants at \(\eta=1\).

Removing the atom at one subtracts \(D\) from every trace.
The radial series then increases after integration, and \(|1-\rho u|^2=(1-\rho)^2+\rho|1-u|^2\) gives the claimed domination or the shifted Fatou argument at divergence.
By the [Haar integral](../../claims/Yin_C_A2206_v1.md#turning-one-conjugation-into-a-scalar-phase), the mean of \(\log(2b)\) is \(-3\log2\).
Its multiplier is \(16(8k-2\nu(A))\), while the surviving logarithm of \(|B|\) has multiplicity \(32\), verifying (3).

### The tests and their scope

The antecedent is equivalent to \(D<1\).
The [two failure cases in C2174](../../claims/Yin_C_A2174_v1.md#the-possible-sequences-under-failure) supply \(0<\nu(A)<1/32\) in the required groups.
Scaling by \(32\) preserves the dense interval assertion and the zero set on the same orbit.
Summability implies limit zero, and finite expansion using the word problem in \(0'\) computes each trace uniformly from the two indices.
The [deletion equivalence](../../claims/Yin_C_A2090_v1.md#statement) is used only universally.
For amenable groups the [affiliated fractions](../../claims/Yin_C_A2189_v1.md#the-scalar-case) allow elimination to an identity block under the domain hypothesis.
In the opposite case the [admissible one-entry tuple](../../claims/Yin_C_A1402_v1.md#the-amenable-question) \((63/64)\) gives \(D=1/2\) after nullity-preserving sparsification.

In each torsion-free class the [injective reduction](../../claims/Yin_C_A2206_v1.md#reduction-and-the-restriction-to-injective-inputs) gives integral ranks from individual finiteness.
Thus the antecedent forces injectivity in this direction, while every injective input satisfies it unconditionally in the reverse direction.
At \(\eta=1\) the scaling cost is at most \(k\log4\), and the reduction controls size and logarithmic loss computably, as needed for both uniform implications.

I found no missing substantive source input in the argument.
[C1863](../../claims/Yin_C_A1863_v1.md#statement) supplies the introductory comparison only.
I checked the cited project results at their interfaces, without reauditing their full proofs or external sources.
This finding covers no Task completion or decision of the open assertions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2207_v1.md#statement) | Entire construction, order, limits, both series, all three threshold criteria, orbit assertions and both integral tests with effectiveness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2207_v1.md#argument) | All four sections, including the mixture, strict inequalities, endpoint and divergence cases, and all declared input interfaces. |
