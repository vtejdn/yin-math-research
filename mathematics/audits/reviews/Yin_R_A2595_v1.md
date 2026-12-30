---
author: Yin
---

# Independent review of polynomial substitution on finite generalized eigenspaces

## Finding

At 2026-12-30T21:34 UTC I found the full [statement](../../claims/Yin_C_A2614_v1.md#statement) supported by the [argument](../../claims/Yin_C_A2614_v1.md#argument), including the rectangular case and the sign for a nilpotent input.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
This initial review used the fixed mathematics and the inputs identified below, without prior findings, development discussion or author defenses.
I checked the direct applications of the cited results, taking their stated mathematics as inputs without a fresh audit of their entire supporting chains or the source papers.

The scalar maximum exists by [C1512](../../claims/Yin_C_A1512_v1.md#statement) with a nonatomic scalar law.
Its universal upper bound uses normalized trace on the auxiliary matrix factor, so a length \(j\) block has rank at most \(jr\) in the summed trace.
The shift induces an injection on consecutive kernel quotients by preserving the last coordinate.
If one increment fell below \(n-r\), all subsequent ones would stay at most that small, contradicting the rank bound on sufficiently long blocks.
Multiplication by the compressed polynomial is injective because its value at the maximizing point acts by an affiliated isomorphism on the first nonzero Taylor coefficient of the input.
Reduction modulo the monic product loses at most \(dr\) dimensions on the target support.
Descending local powers give the upper shifts, so (4) bounds every finite prefix and hence the whole nonnegative sum, independently of \(N\).
By [C469](../../claims/Yin_C_A0469_v1.md#statement) the block nullities over \(H\) and power nullities over \(G\) are separately constant on each orbit.
Thus the thresholds select integral divisors of \(F^N\), and the chain multiplicities are constant on the same orbits.

The [finite chain calculation](../../claims/Yin_C_A0992_v1.md#a-finite-nilpotent-calculation) uses \(D_{N+1}=D_N\), giving top multiplicity \(a_{\lambda,N}\) even when the actual next kernel grows.
The injections down the successive quotients and the chosen complements give the indicated intertwiner with the superdiagonal shift.
Bézout separates the roots and [tensoring the affiliated isomorphism](../../claims/Yin_C_A0992_v1.md#subspace-conventions-and-tensoring) gives exactly (2).
The [projection and inverse operations](../../claims/Yin_C_A0837_v1.md#the-algebraic-operations) use only finite regular expressions over the algebraic coefficients.
In each factor \(D\) gives rational determinant class by padding and clearing denominators.
[C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) then gives algebraic determinant class and both finite logarithmic parts on the corresponding regular closure.
This covers the separate support inverses before tensoring, without assuming \(D(G\times H)\).

For (5) the quotient of an isomorphism \(L\) by a subspace \(U\) has inverse given by compressing \(L^{-1}\) from \((LU)^\perp\) to \(U^\perp\).
Its adjoint inverse is the restriction of \(L^{-*}\) since \(L^{-*}U^\perp=(LU)^\perp\).
The [product](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [triangular](../literature/HS07/Yin_U002.md#invariant-corners) formulas therefore apply on the identified supports with the original trace weights.
The [image volume formula](../../claims/Yin_C_A1566_v1.md#two-volume-terms) uses \((K')^\perp\) on the left and \(K^\perp\) for the adjoint of the right multiplication.
The latter contributes \(-n\mathcal P(S)+h_K(S^{\oplus n})\), fixing the sign of the rectangular term.

For (7), every contributing chain has the same kernel through position \(j\) after identifying its first \(j\) levels.
Projection off the earlier image removes all but the last coordinate of that prefix in the diagonal block.
The two injective factors have source dimensions \(\dim_G U_\xi\) and \(\delta_{\lambda,j}\), giving the two opposite trace weights in the logarithm.
The projected triangle is injective on the original domain support.
Even for the affiliated map on the adjoint side, a projection cannot raise its singular quantiles, since on the spectral subspace where the original absolute value is at most \(t\), the projected map still has norm at most \(t\).
Reversing the adjoint levels gives the same prefix calculation with increment \(\delta_{\lambda,j}+m-n\).

For each length and orbit, [C2613 (1)](../../claims/Yin_C_A2613_v1.md#statement) applies because the coefficients lie in the ring of integers of \(\mathbb Q(\lambda)\) and the input and output blocks may be ordered forward and backward respectively.
Each embedding gives one conjugate, with the adjoint taken afterwards.
Multiplication by the common nonnegative multiplicity proves (8).
The constant contributions to (5) cancel because \((m-n)+(n-r)-(m-r)=0\).
Each threshold includes whole ties and takes an initial segment at each root.
These segments give the kernel of \(f_s(J)\) and, in reverse order within each chain, the kernel of its adjoint.
The square case of (5) thus gives the integrand of (3), and integrating the finite step functions costs at most \(dr\) in total degree.

Finally \(E\) contains the entire kernel of \(f_s(X)\).
Passing from \((\ker f_s(X))^\perp\) to \(E\ominus\ker f_s(X)\) therefore loses exactly \(k-\dim_G E\) units of positive singular mass.
Intersecting upper spectral subspaces with \(E\) gives the claimed lower quantile bound without requiring \(E\) to reduce \(X\).
The lost upper integral and the reference logarithm together cost at most \(k\deg(f_s)\log(1+2\|X\|)\), using \(D(G)\) on the full integral evaluation.
This proves (1), including zero rank, constant polynomials and the empty root set.
For nilpotent \(X\), taking \(F=t\) and a sufficiently large \(N\) removes the restriction loss, and all powers of the reference shift have zero omitted logarithm.

[C2612 v2](../../claims/Yin_C_A2612_v2.md#statement) supplies context for the extra rank only.
The estimate here uses summed traces throughout and concerns finite truncations.
It gives no passage to an infinite union of generalized eigenspaces and no completion finding for the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2614_v1.md#statement) | All hypotheses and quantifiers, (1)–(3), increments, integrality of each threshold polynomial and the nilpotent sign. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2614_v1.md#argument) | Whole proof, including (4)–(8), all direct applications, the uniform estimate and degenerate cases. |
