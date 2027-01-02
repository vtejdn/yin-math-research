---
author: Yin
---

# Independent review of the integral comparison in C3083

## Finding

At 2027-01-02T11:47 UTC I independently checked the full statement and argument of C3083 v1 for Yin.
I worked in an isolated agent context and took no part in developing the proof.
I received the fixed claim, the A0006 v2 contract and the three fixed inputs below, without prior findings, assessments, development discussion or author defenses.
I found the argument valid at the stated scope, including the uniformity over groups and nonzero inputs at fixed \(k,b\).

### Polynomial estimates

The recurrence for \(2T_j^{\rm Ch}\) starts at \(2\) and \(h+2-x\).
Replacing just the constant basis vector by \(1\) leaves the change from monomials integral triangular with diagonal \((-1)^j\).
At dyadic sizes the coefficients of the powers of \(D\) in C3080 are nonzero constants times the distinct powers \(m^{n-1-j}\) by the sign calculation in C3082.
The evaluation matrix at any \(n\) distinct admissible \(m\)'s is therefore invertible, independently of the auxiliary column.

The new column has squared fiber norm \(S=h+2-z^2-z^{-2}\).
Taking the constant coefficient of \(S|Q_j(S)|^2\) gives \(h+2\) for \(j=0\) and \(2(h+2)\) for \(j>0\).
The multiplier in C3013 with upper part of its last column replaced by ones and its inverse still have norm at most \(C_0=1+3\sqrt h\), since \(|u_h|^2=1+4\sin^2\theta\) at \(z=e^{i\theta}\).
Thus each decreasing trace quantile \(x\) of \(D_B\) compares within \(C_0^2\) with the corresponding quantile \(y\) of the padded list \(|1-v|^2s^2\) augmented by the extra \(1\), as in C3082.
In particular the lower integration range \(|1-v|\le c_0\min(1,1/(\sqrt n\,s))\) for \(s>0\) still gives \(x\le h/2\) and \(nx\le C_0^2c_0^2\) for sufficiently small fixed \(c_0\).
Its contribution has order \(\min(s^2,n^{-3/2}/s)\) by the chordal density at zero.
The upper integral in C3082 (5) uses the same density and comparison constants, and the extra exponential term is absorbed since \(F_{\sqrt n}\ge b^{-3}\|B\|_2^2\ge b^{-3}\).
Zero singular values make no contribution.

For the new affine argument the derivative of \(a\) is \(-1/\sqrt{(h+2-x)^2-4}\) on \([0,h/2]\).
Its absolute value has positive lower and finite upper bounds depending only on \(h\).
On the rest of the spectrum the strict gap between \(\max(1+h/4,1+2b^2)\) and \(1+h/2\) gives exponential decay relative to \(\rho^{2n}\), hence the required upper envelope since \(x\le h+4+4b^2\).
The shift from \(n\) to \(n-1\) and the reset at \(n=1\) change only constants.
Integrating with weight \(x\) proves the middle comparison in (5), and monotonicity of \(F_a\) gives the ratio bound.
The last polynomial therefore forces the lower norm bound for every real comparison.

### Integral map and finite restrictions

Killing \(V\) sends \(X_B\) to \(X_0\) and respects products and adjoints.
In position \((1,h)\) the quotient of either polynomial column is \(1\) at degree zero and \(z^{2j}+z^{-2j}\) at degree \(j>0\).
This proves the two duality identities and annihilates each difference under every \(f_i\).
Local finiteness then gives \(N^2=0\), the inverse \(I-N\), and the quotient identity on all finitely supported columns.

The extra summand of \(D_B\) has upper block \((2-v-v^{-1})AA^*\) and zero elsewhere.
Each occurrence sacrifices two units of possible \(z\) height and adds at most one to the absolute \(v\) exponent.
At height \(2i\) in a term of degree \(j<n\) there can be at most \(j-i\) such occurrences, with at most one more power of \(v\) from \(X_B\).
This leaves at most \(2(n-i)+1\) coordinates for the prescribed matrix position and \(G\) label.
On the \(n\)-th support space every \(f_i\) with \(i\ge n\) vanishes, and the space contains the differences for \(i<n\), proving invariance in both directions and integral unimodularity.
With \(t=n-1-i\), the rank-one terms in reverse order are bounded by \(C H_n(1+t)^2\rho^{-t}\) since \(H_{i+1}\) is uniformly bounded below.
Removing the first \(j-1\) terms costs rank at most \(j-1\), and summing the remaining tail gives (6) independently of the space dimension.

### Excess and the contract

The argument of C3080 for (2) and (4) covers any full-rank integral square matrix with unit Smith factors, including both restrictions here.
It gives \(E_p=\sum_i\sigma_i^p-l\) with \(0<p\le2\).
For a real matrix of absolute determinant one the product of the other singular values is \(1/s\) when the largest is \(s\).
The comparison at degree zero forces \(s\ge\sqrt{1+2/(h+2)}\), so \(s^p-1-p\log s\) bounds a positive multiple of \(s^p\) uniformly in \(l\).
For the constructed restriction the initial space of \(N\) is orthogonal to its range because the range lies in the kernel.
The resulting shear blocks and their inverses are orthogonally conjugate by sign changes.
Each block contributes \(O_p(\sigma_j^2)\) for \(\sigma_j\le1\) and \(O_p(\sigma_j^p)\) otherwise.
Thus (6) sums to \(O_p(H_n^p)\), including at \(p=2\), and identity padding adds zero excess.
This proves both comparisons with the infima without assuming a dimension bound or a bounded infinite extension.

At \(n=4^r\) the scaled cost \(n\rho^{-2n}H_n^2\) equals \(2^{-r}F_{2^r}\).
The nonnegative sum in C3082 (3) therefore applies verbatim, allowing infinity and preserving effective constants at \(q=1\) for positive rational \(p\).
The positive log integral is at most \(k\log b\), and the negative part has integral \(J_1(B)\).
This establishes the individual and uniform tests over the original inputs, including any restricted class or template, with zero handled separately.
It leaves the general bounds and A0006 v2 completion open.

### Source scope

I found the fixed references sufficient for all uses in C3083.
I checked the changed hypotheses in the multiplier, heat estimate and interpolation arguments, and the scope of the general formulas for the two positions.
I treated the auxiliary group data, trace comparison and arithmetic functional rules underlying the supplied claims as inputs.
This review does not independently audit their earlier proofs or external sources.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3083 v1 statement](../../claims/Yin_C_A3083_v1.md#statement) | All hypotheses, quantifiers and conclusions (1)–(4). |
| [Finding](#finding) | [C3083 v1 argument](../../claims/Yin_C_A3083_v1.md#argument) | Whole proof, including (5)–(6), the modified column and the cost infima. |
| [Finding](#finding) | [C3082 v1 argument](../../claims/Yin_C_A3082_v1.md#argument) | Interpolation, hyperbolic estimates, the proof of (5) and summation for (3). |
| [Finding](#finding) | [C3080 v1 statement](../../claims/Yin_C_A3080_v1.md#statement) | Scale recursion, tensor parameters and omitted-zero moment. |
| [Finding](#finding) | [C3080 v1 argument](../../claims/Yin_C_A3080_v1.md#argument) | General finite and infinite place formulas (2) and (4) applied to unimodular matrices. |
| [Finding](#finding) | [C3013 v1 statement](../../claims/Yin_C_A3013_v1.md#statement) | Auxiliary group and central coordinate. |
| [Finding](#finding) | [C3013 v1 argument](../../claims/Yin_C_A3013_v1.md#argument) | Multiplier and inverse bounds after padding and changing the column. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization and individual and budget quantifiers for the reduction only. |
