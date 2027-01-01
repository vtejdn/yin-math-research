---
author: Yin
---

# Independent review of the scalar spectral bound and its central lifts

## Finding

On 2027-01-01T12:50 UTC an isolated reviewer agent for Yin checked the entire [statement](../../claims/Yin_C_A2914_v1.md#statement) and [argument](../../claims/Yin_C_A2914_v1.md#argument) of C2914 v1.
The reviewer had no part in the proof development and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the specified upstream inputs and the preprint passages without earlier findings, assessments or author defenses.
I find the implications under (1) and under (1) with (4) proved at their stated quantifiers.
The application to a particular finitely generated torsion-free example remains conditional on the two torus conclusions of Ope26ak.

### The projection and the uniform estimate

In [C1187 v1](../../claims/Yin_C_A1187_v1.md#statement) the parameter multiplies \(a_1b_2\), so the ordered pair has exactly the positive commutator phase of C2914.
The formal polynomial isomorphism at zero identifies the rank kernel with \(\mathbb Zt\), even though evaluating at zero loses the slope.
Choosing the sign of \(r\beta\) gives slope \(p=|r|\).
Complementing the subtracted projection makes \(Q\) a standard coordinate projection.
Complementing the common stabilizing projection over the group algebra adds the same free summand to both sides, so \(Q\) can still be taken diagonal with entries zero and one.
This matters for rational coefficients in (8).
Restriction of the regular representation to the subgroup is a sum of regular copies.

The cut of the selfadjoint approximation defines a section on a small closed interval by norm continuity applied to the spectral cutoff in the proof.
The straight segment at zero stays within \(\epsilon\) of \(P\), hence its cut preserves the class.
Restriction compatibility gives the summed trace \(q+pt\).
The [gauge argument](../../claims/Yin_C_A1187_v1.md#sections-and-restriction) applies to the universal pair since averaging kills every nonconstant ordered monomial and is faithful on positive elements.
Every tracial state is constant on the gauge orbit of the projection by homotopy invariance, so averaging gives that same trace even for reducible representations at rational \(t\).

Choosing \(W\) before \(B\) leaves a uniform coefficient bound \(C\) independent of all the other unitaries.
For the first block the norm change is at most \(\|B_t-P_t\|(1+C^2(\|B_t\|+1))\), and for the second it is at most \(C^2\|B_t-P_t\|\).
The same bounds at zero with \(P\) give the strict upper estimate there.
The support traces of \(QWP_t\) coincide, so the excess of the domain over the codomain forces a kernel of trace at least \(pt\) for \(t>0\).
For \(t<0\) the adjoint forces the opposite excess inside \(Q\).
The corresponding exact block is the identity on that kernel, giving the lower norm bound after perturbation.
The added commutator block covers both endpoints and the complement of the small interval modulo one.
At \(t=0\) one may take \(E=0\).

Diagonalizing the real two by two matrix for multiplication by \(i\) gives the two coefficient choices simultaneously for all words.
Conjugation in the regular basis controls both summands at zero, and retaining the first summand preserves the summed trace bound elsewhere.
On the complement of \(I_k\otimes P'\), (10) bounds the quadratic form of \(X^*X\) above by \(1/8\) on unit vectors.
On the range of \(E\), (9) bounds it below by \(1/4\) on unit vectors.
Thus \((I_k\otimes P')E\) has initial support \(E\), giving \(\tau(P')\ge |t|/k\) without commutation of these projections.
At zero \(k\rho^2<1/(64k)\), and scaling by \(D^2\) sends the threshold \(1/(8k)\) to \(2m\).
Clearing each entry before squaring gives integral squares.
Even powers preserve the same mass with factor \(2^{2j}\).

### Fibers, word lengths and logarithms

The [central Fourier coordinates of C1080 v1](../../claims/Yin_C_A1080_v1.md#the-circle-and-the-first-variation) use angle \(2\pi t\) here.
The cocycle identity makes the phased right translations commute with the left ones, and their orbit of the trace vector spans the basis.
This proves faithfulness at each character.
The polynomial moments depend only on central products of lifted letters, so the finitely generated subgroup containing \(h=[\tilde u,\tilde v]\) suffices even for larger groups.
Uniform spectral bounds give weak continuity from these moments, while conjugation gives evenness.
Positive mass in \([2m,\infty)\) at every nontrivial character forces the asserted norm discontinuity.

For the polynomial ramp, the indicated shift and rescaling give bounds \(1/9\) and \(8/9\) on the low and high intervals respectively, sufficient for the stated weaker estimates.
The support of \(f(Z)^N\) has word length at most \(CN\).
Only central words contribute to \(q_N\), so summing the squared frequencies up to \(D_N\) bounds its second derivative by \(O((1+D_N)^3)\).
Evenness eliminates the linear term at zero.
The lower difference \(\gamma(3/8)^N-4^{-N}\) at distance \(2^{-N}\) therefore forces \((1+D_N)^3\gtrsim (3/2)^N\) for all large \(N\).
Taking the integer part of \(n/C\) and allowing the fixed substitution cost in an overgroup preserves a positive exponential rate.
The doubling hypothesis of [C1189 v1](../../claims/Yin_C_A1189_v1.md#statement) gives at most polynomial growth of the displacement bound \(Cm\ell(m)\) by iteration.
Changing fixed lifts adds at most a linear error to closed word coordinates as in [its argument](../../claims/Yin_C_A1189_v1.md#closing-the-words).

In [C1867 v1, (1)](../../claims/Yin_C_A1867_v1.md#statement) the independent Haar variable is retained both on the group and on each fiber.
For \(X=Z_t/m\) or \(Z_L/m\), bounded positivity gives \(H(X^N)=NH(X)<\infty\).
The circle formula gives injectivity, so the full and omitted-zero logarithms agree and scaling contributes exactly \(\log m\) in the scalar trace.
Only the bounded continuous function \(\log^+(s/m)\) needs to be integrated against the spectral laws.
The gap at zero follows from \(m-\|Z_0\|>0\).
The excess is at least \(\gamma |t|\log 2\) near zero, inconsistent with a zero derivative of an even function.
This finite positive excess settles neither lower-bound question of A0006 v2.

### Source scope

I checked the cited upstream results for applicability, taking their stated inputs as given.
The rank-zero observation in the introduction is valid as a comparison with [C2913 v1, condition 4](../../claims/Yin_C_A2913_v1.md#compatible-maps-on-projection-classes).
An odd-trace class in the specified intersection would violate that condition, and the killed class alone supplies none.

I checked [Ope26ak, 23 September 2026, Theorem 1.1](../../literature/pdf/Ope26ak.pdf#page=1), [pp. 67–69](../../literature/pdf/Ope26ak.pdf#page=67) and [pp. 80–83](../../literature/pdf/Ope26ak.pdf#page=80).
Proposition 8.8 and Lemma 8.9 give the asserted integral vanishing with \(r=1\) at a sufficiently late coordinate and then in its finitely generated subgroup.
Section 9.2 restricts the negative of the class of Proposition 7.11, changing the evaluation on the ordered pair \((z,x)\) from \(-1\) to \(1\).
In the bar convention of Lemma 7.9 the two triangles give \(c(u,v)-c(v,u)\), exactly the central difference between the two orders of multiplication in the extension.
Normalizing a cocycle by subtracting its constant value at the identity pair changes it by a coboundary and preserves this difference.
Finite generation follows by adjoining \(h\) to lifted generators, and a torsion element must project to the identity and then vanish in the cyclic kernel.
I found no missing source justification for the local deductions at this conditional scope.
This review does not certify the preprint proof, reprove the upstream Claims or cover Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2914 v1 statement](../../claims/Yin_C_A2914_v1.md#statement) | All hypotheses and conclusions, including uniformity, central lifts and the conditional example. |
| [Finding](#finding) | [C2914 v1 argument](../../claims/Yin_C_A2914_v1.md#argument) | Entire local proof and applicability of the cited inputs, with Ope26ak taken conditionally. |
