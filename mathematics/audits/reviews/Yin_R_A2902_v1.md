---
author: Yin
---

# Twisted traces on assembly classes and diagonal copies in C2912 v1

## Finding

On 2027-01-01T12:25 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A2912_v1.md#statement) and [argument](../../claims/Yin_C_A2912_v1.md#argument) of C2912 v1, including the applicability of the cited inputs.
The reviewer had no part in developing the proof and received the fixed mathematics and selected original passages without prior findings, development discussion or author defenses.
I found no gap in the assembly assertion or in the deductions under the stated band hypotheses.

### The assembly pairing

Definitions 3.3 and 3.5, Theorem 4.1 and Remark 2.6 of [Lan15, pp. 606–608](../../literature/pdf/Lan15.pdf#page=4) give the required pairing followed by the regular quotient for countable torsion-free discrete groups.
Compact subsets of a CW model lie in finite subcomplexes.
Replacing a finite subcomplex by a homotopy equivalent finite simplicial complex preserves the pairing by pullback of the bundle and pushforward of the \(K\)-homology class along the homotopy inverse.
The left multiplication convention agrees with [(5)–(7) of C1171 v1](../../claims/Yin_C_A1171_v1.md#argument), independently of the dimension restriction later used there.

In the homogeneous bar model a lift of an ordered simplex with initial coordinate \(1\) has subsequent coordinates \(g_{a_0a_j}\).
Normalizing instead at vertex \(a_j\) multiplies the lift on the left by \(g_{a_0a_j}^{-1}\), giving exactly the stated chart transitions.
The cocycle identity on \(l,a,b,c\) gives \(\delta b^i=a^i\), including repeated indices, so the negative sign in the scalar phase cancels the multiplier.
The supported partition factors make the projection entries jointly continuous in their scalar coefficients even at chart boundaries.
They give a projection over the section algebra with base \(W\).
Evaluation commutes with the Kasparov pairing.
The norm hypothesis extends to sections by uniform approximation, and the matrix trace is continuous by the identity coefficient and the fixed matrix size.
The \(1/8\) comparison keeps the straight segment within \(1/8\) of a projection in each fiber.
Thus the spectral cut and stable comparison in [C2911 v1](../../claims/Yin_C_A2911_v1.md#simultaneous-pullbacks-and-the-trace-at-the-identity) identify the trace germ without requiring an inverse on \(K\)-theory for evaluation.

Theorem 5.3 and (5.4) of [Sch05b, pp. 411–412](../../literature/pdf/Sch05b.pdf#page=25) apply to the compact base and separable coefficient algebras.
For (4) the odd base class pairs into the zero odd group of a point.
Multiplicativity needs a separate check when both coefficients are odd.
In separate matrix factors their unitaries define a map from \(C(\mathbb T^2)\), and point evaluation kills the product of the two generating odd classes.
Integrating its zero virtual rank against the pulled-back matrix trace gives zero, irrespective of the graded interchange sign.
The diagonal subgroup representation is a sum of twisted regular copies by the cocycle identity on each coset, and its identity trace is the product trace on that image.
The transition phases multiply under this inclusion, proving (5).

[LO01b, p. 15](../../literature/pdf/LO01b.pdf#page=15), Theorem 5.5 for the trivial group, gives a rational ring isomorphism on this finite complex.
After extension to the reals the rank-zero ideal is nilpotent, so \(v_0=1\) by idempotence and the logarithm gives unique roots in rank one.
The integral logarithm defect of the transition functions of \(L_i\) is \(-a^i\) in the displayed convention.
Its power in (1) vanishes after pullback, so the exponential Chern character kills \(([L_i]-1)^{n_i+1}\), also when \(n_i=0\).
Equation (6) follows first for rational vectors and then after pairing by scalar continuity.
Every coefficient in the product binomial basis is an integral index, so negative lattice points are included as well.

### The voltage class and the band

I checked [Ope26e, pp. 26–27](../../literature/pdf/Ope26e.pdf#page=26), [pp. 34–37](../../literature/pdf/Ope26e.pdf#page=34) and [pp. 40–42](../../literature/pdf/Ope26e.pdf#page=40) in the local preprint identified by C2911 v1 against its [extension construction](../../claims/Yin_C_A2911_v1.md#an-integer-extension-from-the-voltage-lifts).
In (7.14) all positive-dimensional cell stabilizers are trivial by the distinguished group endpoint or oriented formal edge.
For the augmentation kernel \(K\) this gives \(\operatorname{Ext}^{j-1}(K,\mathbb Q)=0\) over \(\mathbb Q\Gamma\) for \(j>2\).
Induction and adjunction for the vertex orbits identify the resulting injection with restriction, with a product of cohomology groups even for infinitely many orbits.

In Lemma 7.12 the action is on the left, while voltages accumulate on the right.
Starting at deck coordinate \(1\) therefore gives voltage \(\rho(h)\) and label \(g_v^{-1}hg_v\).
Deck translation preserves the lifted voltage assigned to each oriented base edge, and the conjugating stems cancel in the cycle chain.
Consequently the word lifts and the path voltage lifts have the same central defect for the product \(hl\).
Putting the central coordinate in the second factor gives discrepancies \((c_X,-c_X)\) by (8.2)–(8.5), with the kernel orientation of C2911.
Lemma 8.3 gives \(2n\) successive infinite cyclic quotients for \(\bar E_{\mathbb Z}\).
Inducing a resolution at each step and using the two-term resolution over the cyclic quotient increases the projective dimension bound by at most one.
Thus the power in degree \(2n+2\) vanishes on each stabilizer and hence on \(\Gamma\) and on all stated pullbacks.

I used the simultaneous norm continuity and band germs of [C2911 v1](../../claims/Yin_C_A2911_v1.md#statement) as fixed inputs.
The [summed trace in C394 v1](../../claims/Yin_C_A0394_v1.md#argument) equals \(1/D\) with \(N=q^n\) already counted, and \(\binom{2n}{n}=2\binom{2n-1}{n-1}\) makes \(D\) even.
The degree \(d=2n+1\) here is independent of the source's tower parameter named \(d\).
Fixing sufficiently large final parameters first leaves \(1/q\) strictly below the cut threshold.
For fixed \(k\) one can shrink the cube to keep every subset sum inside the single-parameter interval.
The retraction restricts each component to the identity or the trivial map on each diagonal copy.
On the full product the twisted regular actions factor spatially, and the coset argument preserves traces on inclusion in \(H\).
This proves (7) for differences of projections with arbitrary remaining factor.

### Elimination and limits

In the order \(d,d-1\) the determinant of the two leading columns is \(2d q^{2d-1}/D^2\).
The interpolation operators commute on the common cube, so each external term can be killed first in its band coordinate, even with a nonpolynomial remaining factor.
They fix the assembly polynomial since \(n\le d-2\).
In \(E_S\) only pure terms of degree \(d-1\) can change.
For \(r=|S|\) between two and \(n\), the indicated mixed coefficient is
\[
        \frac{2d q^{2n}}{D}\,\frac{(2n)!}{(2n+1-r)!}.
\]
Its largest exponent exceeds \(n\), and only supersets of \(S\) contribute.
Descending elimination leaves \(m=2P(0)\), impossible for either sign of odd \(m\), including the empty elimination case \(n=1\).
The same leading columns prove the one-coordinate rational independence.

For (3) the alternating sum kills every nonconstant monomial whose support misses a coordinate.
At \(k=d\) the full-support term of \(F_{x_k}\) is \((d!q^d/2)\prod_i s_i\), which cancels under simultaneous reversal.
For \(k>d\) only \(1/2\) remains.
These equalities concern the chosen trace germs and leave the [conjugate sum of C2909 v1](../../claims/Yin_C_A2909_v1.md#statement) undecided for these classes.

The comparisons with [C1166 v1](../../claims/Yin_C_A1166_v1.md#argument), [C1404 v1](../../claims/Yin_C_A1404_v1.md#argument) and [Mat06, §§5.2–5.3, p. 16](../../literature/pdf/Mat06.pdf#page=16) introduce no hyperbolicity, root bundle or twisted trace-range assumption into (6).
I accepted the cited ordinary theorems at their stated scope without auditing their proofs.
The preprint construction and estimates, including the voltage support and sampling assumptions, and the upstream band analysis remain inputs.
This review covers their use here and makes no completion finding on either lower-bound question of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2912 v1 statement](../../claims/Yin_C_A2912_v1.md#statement) | All hypotheses and conclusions, including separate degrees, odd multiples, rational independence and both diagonal thresholds. |
| [Finding](#finding) | [C2912 v1 argument](../../claims/Yin_C_A2912_v1.md#argument) | Entire proof and source applicability, with the construction, estimates and upstream band results assumed as specified. |
