---
author: Yin
---

# Matched words and the oscillation at a fixed input

## Finding

At 2027-01-01T06:16 UTC an independent agent for Yin checked the full statement and argument of C2885 v1 against the fixed inputs below.
The reviewer had no part in developing the proof and received no prior verdict on it, development discussion or author defense.
The review used the cited results as given and checked their applicability.
The displayed excerpt of C2870 v2 also included the beginning of its finite lift argument, which supplies no additional premise here.

**Mathematical finding.**
The argument establishes (1)–(3) and the prediction bound as stated.
In particular the unbounded choice of test order as a function of multiplicity creates no uniformity requirement on the real approximation.

For (4), the inverse of each allowed gate is allowed, so \(U^*V\) is a word on the same \(N\ge9\) coordinates.
Its shift pattern bounds the support of \(P_\pm\) before the extra tests are chosen.
Each coefficient variable is a site entry of the top block of \(A(P_\pm)\) with input at the identity.
Multiplication by the fixed dyadic \(U\), then by \(T_d\), and formation of either Gram matrix give rational polynomials in those variables.
A translated entry selects one coefficient at the relative label, possibly zero.
Thus finitely many entry polynomials suffice, and determinants of bounded order formed from them also give a finite list.
C2881 applies to the resulting tests themselves, so cancellations, including exact zeros, are covered without inferring relative precision after addition.
Operator norm convergence controls every coefficient on these fixed supports.
Right multiplication by \(M\) only permutes, signs and right translates columns of both \(U\) and its image.
All the means are consequently preserved there and continuous at both targets, even for \(p<1\).
The added block for \(s>0\), or injectivity on every right coset for \(s=0\), keeps the relevant output norms positive.

The ordinary coefficient Gram matrix has trace \(N\bar z\).
Removing a unit vector of Rayleigh quotient \(\bar z\) leaves the same average on the compression until dimension one.
Ordinary rotation density and signed permutations therefore give the upper endpoint by concavity.
For the lower endpoint the trace of the conjugated coordinate projection is \(l\), and
\[
 \mathrm t(PY)\le lc+\mathrm t((Y-c)_+)
       =lc+d\int_0^k(a(t)-c)_+\,dt .
\]
At a cutoff for mass \(l/d\) in the original law this equals \(\sum_{i\le l}b_i\), including any needed fraction of an atom.
Maximizing the partial sums minus \(lc\), including \(l=0\), gives the positive part inequalities.
Equal totals cancel any affine term, so the slope drop argument needs no monotonicity of the cost.
Only the simultaneous convergence of the energies from C2870 is needed for sharpness.
Injectivity ensures positivity of every block average and every word energy at fixed \(d\), sufficient for the logarithmic comparison and convergence.
The zero input has constant energies.
The same approximants work for finitely many costs, and the triangle inequality for a common prediction gives half the gap in the limit.
The constant midpoint realizes that worst error using the two endpoint values.

Repeating a word preserves its means and removes the smaller dimensions allowed in C2880 (7) from consideration without changing the infimum.
Subtracting this infimum from the common upper endpoint gives the first identity in (2).
For the second, after subtracting the kernel term, the expression inside the supremum is exactly
\[
 -\frac1{2k}\int_{(0,\infty)}\log(x+2^{-2j})\,d\mu(x),
\]
where \(\mu\) is the summed spectral law of \(T^*T\).
The negative logarithms increase and have a common finite lower bound on the bounded spectrum.
Monotone convergence after a constant shift gives \(-\mathcal P(T)/k\), allowing infinity and giving zero for \(T=0\).

For (3), summing \(p\)-th powers over copies and right cosets gives the same upper ratio \(K_{p,s}\) for all columns.
This ratio is finite and positive in the allowed cases.
C2880 (3) applies with one near maximizing finite vector for every type since \(u=2p/(2-p)>0\).
Equal type counts and bounded logarithms on a vanishing exceptional fraction preserve each chosen mean \(L_s\) and give the required strict margin for \(R\).
Both starting words can first be fixed to any finite accuracy or any specified finite separation when the infimum is \(-\infty\).
Repetition to a common multiplicity precedes imposing its tests by (4), so the strict margins survive.
The difference between \(B(Q_-)-B(Q_+)\) and \(L_s(Q_+)-L_s(Q_-)\) is \(R(Q_-)-R(Q_+)\), of absolute value less than \(\epsilon\) on \(\mathcal M_\epsilon\).
This also gives the limit for infinite oscillation.
At \(p=1\) the factor one half follows from \(H_{1/2}=2\log(\|q\|_1/\|q\|_2)\) for normalized coefficient squares.

**Sources and limits.**
The identified internal inputs suffice for the uses checked here.
The kernel limit was checked directly above and agrees with C2880 (2).
This finding does not re-audit the underlying proofs of C2870, C2880 or C2881.
The normalization matches A0006 v2, but the identities alone decide neither finiteness nor a complexity or template bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2885 v1 statement](../../claims/Yin_C_A2885_v1.md#statement) | All prescriptions, costs, oscillations, ratio constraints and prediction error. |
| [Finding](#finding) | [C2885 v1 argument](../../claims/Yin_C_A2885_v1.md#argument) | Entire proof, including both target approximations, extrema and limits. |
| [Finding](#finding) | [C2881 v1 statement](../../claims/Yin_C_A2881_v1.md#statement) | Matching arbitrary extra rational polynomial tests on the site arrays at fixed dimension. |
| [Finding](#finding) | [C2881 v1 shift pattern](../../claims/Yin_C_A2881_v1.md#a-fixed-shift-pattern) | Choice of finite supports before the tests. |
| [Finding](#finding) | [C2870 v2 statement](../../claims/Yin_C_A2870_v2.md#statement) | Allowed words and extension, trace units and simultaneous energy approximation. |
| [Finding](#finding) | [C2870 v2 ordinary rotations](../../claims/Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation) | Ordinary orthogonal approximation at the upper endpoint. |
| [Finding](#finding) | [C2880 v1 statement](../../claims/Yin_C_A2880_v1.md#statement) | Column prices, kernel correction and simultaneous approximation with bounded exceptional logarithms. |
| [Finding](#finding) | [C2880 v1 extrema](../../claims/Yin_C_A2880_v1.md#taking-the-two-extrema-together) | Extension of the ratio bound and the normalized logarithmic infimum (7). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero normalization and scope of the lower-bound questions only. |
