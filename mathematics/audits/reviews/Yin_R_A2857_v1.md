---
author: Yin
---

# Local matrix prices and the slopes of integral frame tests

## Finding

At 2027-01-01T03:58 UTC an isolated agent for Yin independently checked the full statement and argument of [C2868 v1](../../claims/Yin_C_A2868_v1.md#statement).
The reviewer had no part in developing the proof and received the fixed claim, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the stated results of C1203 v1 and the source passages below.
No prior review, assessment or development discussion was consulted.
The argument establishes the stated slope formulas and the simultaneous restrictions on the infimum, including the order of approximation and the endpoint qualification.
The review takes C1203 v1 (1)–(7) as given and checks its applicability.
It does not review the proof of C1203 or certify completion of A0006.

### Matrix prices and normalization

[Ope26v, p. 3](../../literature/pdf/Ope26v.pdf#page=3) and [Ope26af, Example 3.2, p. 25](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=25) support the matrix calculation at distance one.
The latter gives invariance under invertible operations over the valuation ring and the width-one direct sum formula, with the example of \(\operatorname{diag}(1,p)\) fixing the normalization.
For an integer matrix \(M\) of full rank \(r\), subtracting \(\log r\) gives \(L_{p,M}\) at scale \(u>0\).
The matrix calculation immediately after [Ope26v, Corollary 2.2, p. 14](../../literature/pdf/Ope26v.pdf#page=14) gives the first-order loss with the opposite sign to \(L'_{p,M}(0)\), as required since the source subtracts local price from geometric price.
The extension to zero and the right derivative follow directly from the finite exponential sum.
These sources suffice for the attribution and interpretation used here.
No general tensor comparison or extension theorem enters the deduction, and their proofs were outside this review.

The determinant valuation is the sum of the elementary valuations.
Thus \(F'_p(0)=(\log p)(v_p(\det Q)-v_p(\det P))/r\), supported on the primes dividing \(\det P\det Q\).
In [C1203 v1 (1)–(2)](../../claims/Yin_C_A1203_v1.md#two-finite-lists-of-columns) set \(k=n\) and use the unrestricted matching columns.
The positive entries have multiplicity \(d_i\) on both sides, so \(r=nc\) and \(\det Q/\det P=\prod_i(e_i/d_i)^{d_i}\).
The unnormalized trace therefore gives exactly the factor \(n/2\) in (2).
For [C1203 v1 (4)–(7)](../../claims/Yin_C_A1203_v1.md#the-rank-losses-at-the-primes) positive definiteness gives full rank and \(r=\sum_i r_i=nc\) even if \(c\) is nonintegral.
The same calculation gives the log ratio of block determinants divided by \(2c\).
The restrictions in C2868 concern the column tests.

### Realization of the restricted tests

Finitely many support conflicts exclude only finitely many right translates in an infinite group.
Right translation commutes with the convolution, so one can separate the added terms in each norm while keeping the same translates for the two signs.
Selfadjointness gives \(E_j(l)=1+K_j(1+l^2)\), and \(2E_j(0)-E_j(1)=1\) supplies a unit choice at every prime, including when \(K_j=0\).
Choosing the two sets of residues successively ensures that the two added coordinate frames give positive mass to common units at each prime.
Taking \(K\) divisible by all primes in \(\Pi\) preserves the prescribed units in the perturbed tests.
The isolated input coefficient has absolute value one.
Cancellation between signs gives \(2nK^2c+2s\) for the frame constant, while each new ratio tends to \(e_i/d_i>0\).
Thus first taking \(K\) large and then repeating the perturbed frame before adding the coordinate frames approximates every initial value.
This also permits arbitrarily negative restricted values if the original infimum is \(-\infty\).

Fix this approximation before choosing \(m\).
Disjointness preserves a unit coefficient and multiplies both squared norms by \(N_i\).
For the sum of outer products, column orthogonality cancels cross terms in the group ring and each equal-translate term gives \(v_iv_i^*\).
After repetition the frame constant is \(Dc\), and the \(D/N_i\) resulting pairs from \(i\) contribute \(D d_i\) diagonal coordinates, including when \(N_i=1\).
Consequently \(\theta_i\) is unchanged.
The two valuations gain the same \(m(a_i+b_i)\), preserving each prime slope and the value of the fixed approximation.
For every precision through \(h\) each matching coordinate is either a unit on both sides or zero on both sides modulo that prime power.
This proves equality of the actual kernels in the common coordinates.

### Uniform estimates and scope

The common unit mass \(\rho_p>0\) is independent of \(m\) and bounds both arguments of the logarithms from below.
For \(s=u(a_i+b_i)\log p\), the difference of the two exponential terms is bounded in absolute value by \(u|a_i-b_i|\log p\,e^{-ms}\le s e^{-ms}\).
With \(C_p=(\log p)\sum_i\theta_i(a_i+b_i)\), the bound in (3) at a prime in \(\mathcal S\) is at most
\[
 \rho_p^{-1}\max\{(em)^{-(1-\alpha)}C_p^\alpha,(em)^{-1}\}.
\]
This tends to zero for every fixed \(0\le\alpha<1\).
For \(u\ge u_0>0\) the absolute derivative of each nonconstant term is at most \((m+1)t_i\exp(-m u_0 t_i)\) with \(t_i=(a_i+b_i)\log p>0\), which tends to zero.
The same lower bound on both denominators controls the logarithmic derivatives.
There are finitely many fixed terms and primes, so one \(m\ge h\) suffices for (3) and (4), with both sums zero if \(\mathcal S\) is empty.
At \(\alpha=1\), the quotient \(|F_p(u)|/u\) tends to \(|F'_p(0)|\) as \(u\downarrow0\) since \(F_p(0)=0\).
Summing the bounds by the corresponding suprema gives \(|A|\le n\eta/2\).

Finally \(T^*T=|T|^2\) squares the positive spectral variable and preserves the zero space.
The positive part of the logarithm has finite integral by boundedness, so doubling remains valid at \(-\infty\).
The coefficient norm is submultiplicative and adjoining an infinite cyclic factor preserves the trace on the original subgroup by the right coset decomposition.
For a fixed word template one can take its adjoint product and, when adjoining that factor, use an extra marking ignored by the template.
These operations preserve the required torsion-free case and explain the reach of the tests for both lower-bound questions.
The estimates supply no uniform control of heights or of slopes from errors of order \(u^\alpha\) with \(\alpha<1\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2868 v1 statement](../../claims/Yin_C_A2868_v1.md#statement) | All hypotheses, both slope identities, simultaneous restrictions, fixed prime slopes and endpoint. |
| [Finding](#finding) | [C2868 v1 argument](../../claims/Yin_C_A2868_v1.md#argument) | Entire proof, source use, approximation, realization, uniform estimates and lower-bound applications. |
| [Finding](#finding) | [C1203 v1 statement](../../claims/Yin_C_A1203_v1.md#statement) | Applicability of the given column and block formulas (1)–(7) only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero, group classes and scope of the reduction for the two questions only. |
