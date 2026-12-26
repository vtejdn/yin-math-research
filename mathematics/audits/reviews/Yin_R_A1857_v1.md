---
author: Yin
---

# Uniform spectral bounds for diagonal products

## Finding

At 2026-12-26T02:51 UTC I completed an independent review for Yin of the full statement and argument of [C1893 v1](../../claims/Yin_C_A1893_v1.md#statement).
I worked in an isolated agent context and took no part in developing the proof.
I formed the initial finding from the fixed mathematics, its direct inputs and the source pages before consulting the decision rows.
I received no prior review conclusions on C1893 or development discussion.
I find the argument valid, including the uniformity in the matrix size and the group.

### The projection test and growth

The diagonal map has squared norm \(n\), and contracting the two matrix indices gives the unnormalized Hilbert–Schmidt pairing at each \(g\).
Parseval bounds the absolute coefficient sum by \(\mathrm t(P^2)^{1/2}\mathrm t(Q^2)^{1/2}\) and gives the identity coefficient in (1) by subtraction.
These sums have at most countable support even for an uncountable group.
The overlap of the two unit vectors in the proof has modulus \(|\tau(Rg)|/b\), giving the triangle inequality via the line projections.
Parseval for \(R\) gives (5), so a nonidentity element of zero displacement would put infinitely many powers in a finite ball.
In (6) the two square sums are \(t-E\) and \(\mathrm t((I-Q)^2)\le n-\mathrm t(Q)\).
This keeps the full \(s/2\) term even for contractions and noncommuting tests.

The finite ball in (5) makes the first noncyclic radius well defined with the stated default.
In the virtually cyclic argument of C1368, torsion-freeness makes the finite kernel trivial and excludes any nonidentity element whose square lies in it.
Thus each nontrivial cyclic subgroup in the noncyclic case has infinite index.
The distinct cosets in C1889 give \(\beta(2j)\ge(j+1)^2\) by appending powers on the right, with no normality assumption.
This rules out eventual linear growth for each fixed generating set.
I checked [TT20, arXiv v3, Theorem 1.12(i), pp. 5–6](../../literature/pdf/TT20--arxiv-v3.pdf#page=5) and accept its statement without auditing the source proof.
The Cayley graph is connected, locally finite and vertex-transitive, and the identity in the generating set makes its powers the closed balls.
At \(d=1\) the contrapositive gives \(\beta(j)>\epsilon_1 j^2\beta(1)\) at every scale with the same \(\epsilon_1\).
Taking \(j=\lfloor1/(2u)\rfloor\) proves (7), including the factor needed for uniformity.
At the default radius \(b\le1\) suffices for the bound on \(\rho^2\), and one representative suffices for the coset count.

### Cyclic restriction and rounding

The coefficient formula in C935 applies entrywise, and every omitted frequency has \(d(g)\ge\rho\), giving (9).
For trivial \(H\), rounding gives \(a\le2\sigma\).
Otherwise, for \(N\) representatives of distinct \(xH\) the state estimate and Bessel's inequality give \(Nb^2/(16|A|)\le b\), since \(\|R\|_2^2=b\).
The coset ball gives \(N\ge c/\rho\), proving (10).
Parseval and nonnegative summation justify the average of \(D\) against the two independent shifts.
At \(E=0\) the chosen inner integral vanishes, giving full translated \(\mu\)-mass to \(B\).
For compact sets of positive measure the two Fourier support spaces have dimensions equal to their measures, and their products transform to convolutions supported in the compact sum.
Thus C935 (3) on \(\mathbb Z\) gives the required lower bound for each iterated sum.
The triangle inequality acts on \(\sqrt D\), so the loss in \(D\) is at most \(\lfloor1/\rho\rfloor^2\).

Write \(X=E/\rho^2\) and \(\ell=|L|\).
The two rounding errors contribute \(4\sigma\) and the trace comparison contributes \(2\sigma+D(z)\), proving (12) without a dimension factor.
For \(A_0\ge1/4\), compactness upgrades full measure to the whole circle and \(14X\lceil1/\ell\rceil\ge A_0\) gives \(X\ge\ell/112\).
For \(0<A_0<1/4\), the exceptional set has measure at most \(A_0\), so at least half the relative measure of \(J\) returns each point to the median value.
Consequently \(14X\lceil2A_0/\ell\rceil\ge A_0/2\).
Together these imply \(X\ge c\min(A_0,\ell)\), also true when \(A_0=0\).
Since \(a\le2X+A_0\) and \(\ell\ge c'\min(1,b/\rho^2)\), this yields (8).

### Trace and spectral ranges

The lower bound on \(\rho^2\) gives the general \(ab\) estimate, and \(a=0\) needs only (6).
Complementing \(P\) preserves the energy, so the small-trace argument can use \(t=a>0\) there while retaining the original \(s\) in (6).
Pairing with a matrix unitary tensored with \(g^{-1}\) bounds the trace norm of \(P_g\) by \(a\).
When \(\rho<u\), (7) then leaves at least \(a/2\) in the defect and outside squared norms, contributing at least \(au^2/2\) to \(E\).
When \(\rho\ge u\), (8) suffices since \(au^2=\gamma^2\min(a,b)\).
Conjugation preserves the trace of projections and takes \(K(P,Q)\) to \(K(Q,P)\), giving the swapped tests.
Replacing \(Q\) by \(\overline Q\) in the scalar formula gives the ordinary entrywise product.

For \(a>0\) the general estimate bounds spectral mass by \(Ch/a\) for \(h\ge0\), including zero kernel at \(h=0\).
Integrating at \(h=ae^{-v}\) bounds the negative logarithmic part, with endpoint atoms immaterial to the integral.
In the stronger range \(h<ca\), a nonzero spectral test forces \(b<a\) and hence \(b\le h/c\).
The interval example has overlap \((a-\operatorname{dist}(y,0))_+\), giving mass \(2h\) below \(a\) and a jump of \(1-2a\) at \(a<1/2\).

The source locators and hypotheses suffice for these uses.
The scalar Laplacian in C936 agrees with (1) after accounting for the conjugated second projection and serves as a comparison.
This finding covers the direct interfaces used here and makes no wider claim about the supporting papers, other project proofs or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1893_v1.md#statement) | All positive contractions with nonnegative trace surplus, (1)–(4), interchange and scalar products. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1893_v1.md#argument) | Whole proof, including uniform constants, degenerate cases and the sharpness example. |
| [Finding](#finding) | [C935](../../claims/Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Subgroup expectation on coefficients and (3) for compact sums on the circle. |
| [Finding](#finding) | [C1368](../../claims/Yin_C_A1368_v1.md#decision-reviewed-cyclic-edges) | Torsion-free virtually cyclic groups in the coset counts. |
| [Finding](#finding) | [C1889](../../claims/Yin_C_A1889_v1.md#decision-reviewed-noncyclic-edge) | Quadratic ball count by distinct cosets and powers. |
| [Finding](#finding) | [TT20](../literature/TT20/readme.md#growth-at-one-scale) | Theorem 1.12(i) at degree one with the first-ball factor, statement and applicability. |
| [Finding](#finding) | [C936](../../claims/Yin_C_A0936_v1.md#decision-reviewed-boundary-differential) | Scalar complementary Laplacian comparison only. |
