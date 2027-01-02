---
author: Yin
---

# Real Fourier coefficients and odd coset rank under inversion

## Finding

At 2027-01-02T10:16 UTC an isolated agent for Yin, outside proof development, independently checked the whole statement and argument of C3067 v1, including the auxiliary correction (5) for both frequency sets.
The reviewer worked from the fixed text, the A0006 v2 contract and the specified upstream mathematics without development discussions, assessments or prior review findings.
The argument establishes (1)–(3) for every fixed \(h\ge1\) and weight sequence in the statement.

### Trace and formal rank

In the decomposition \(\ell^2(K_h)=\ell^2(L)\oplus s\ell^2(L)\), multiplication by \(F+sG\) gives block columns \((F,G)\) and \((uG^\sigma,F^\sigma)\), since \(Hs=sH^\sigma\) entrywise.
This calculation extends the convention of [C1382](../../claims/Yin_C_A1382_v1.md#the-norm-and-the-rank) to simultaneous inversion of all \(h\) generators.
The unitary change of coordinates transports the spectral projections of \(|X|\) on its input space, so [C399 v4](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) doubles the unnormalized trace for rectangular matrices as well.
Consequently \(2r(X)\) is the Haar mean rank and \(2b_X=b_B\).
Reflection and multiplication by \(u\) preserve the derivative bounds since \(M_i M_j\le M_{i+j}\) and \(M_i\ge1\).

For each fixed \(\phi\), reality makes the \(j\)-th derivative of \(H^\sigma\) at \(\pi\) equal to \((-1)^j\overline{\partial_\theta^j H(\pi,\phi)}\).
The coefficient factor \(i^{-j}/j!\) therefore converts the involution into coefficient conjugation fixing \(z\).
The Taylor map preserves products by Leibniz's rule, regardless of convergence.
With \(U=-e^z\), block multiplication gives \(BJ_{\rm in}=J_{\rm out}B\) for the stated semilinear maps, so on the image \(Q\overline Q=U I_j\).
If \(\det Q\) begins with \(d z^m\), comparison gives \(2m=0\) and \(|d|^2=(-1)^j\), forcing even dimension, with zero image immediate.

### The two rank cases

In the varying case the flat set of maximal minors has measure strictly between zero and one by [C3065](../../claims/Yin_C_A3065_v1.md#maximal-minors-and-the-integral-criterion), so its [exterior volume](../../claims/Yin_C_A3065_v1.md#elementary-properties-of-the-neighborhoods) has the requisite linear lower bound.
In the essentially constant case continuity of the minors makes the essential rank equal to the maximum \(l\), which must be odd for nonintegral \(r(X)\).
All larger minors vanish identically, bounding each formal rank by \(l\), hence by \(l-1\).
All pure \(\theta\) derivatives of each \(l\)-minor vanish on the entire slice, so tangential differentiation gives every mixed derivative there.
In both cases the existence of a flat point of a nonzero minor excludes \(\sum a_j=\infty\) by the level comparison in the proof of C3065.
In the constant case the common flat set is null, so removing it from the strip of width \(w\) on each side still leaves measure \(w/\pi\).
Thus C3065 (3) gives (1) after the trace division in either case.
For \(q>0\), integrating the count against \(q t^{q-1}\,dt\) and substituting \(v=lt\) gives the factor \(l^{-q}\) in the lower bound.
The omitted bounded interval contributes a finite amount because \(W_M\le\sum a_j\).
C3065 (6) and its series comparison now give the divergence implication in (2).
Boundedness controls the positive logarithm at \(q=1\).

### Simultaneous rounding and sharpness

The two rescaled transitions of [C3064 (3)](../../claims/Yin_C_A3064_v1.md#distances) fit strictly inside any prescribed open interval when \(\sum a_j<\infty\).
On the plateau of \(\chi\), the derivative estimate for a unit coefficient polynomial gives \(a^2\ge c v^3 e^{-C_2 n}\) at every inner value of modulus \(v\).
The [disk estimate in the proof of C2621 (5)](../../claims/Yin_C_A2621_v1.md#an-exponential-lower-bound-for-a-moment-matrix) applies with fixed radius inside the strip and a number of steps independent of \(n\).
Propagation is over a full period \(2\pi p\), including for \(p=2\) when the integration interval covers only half a period.
Orthogonality there bounds the supremum below by \(1/\sqrt2\), giving the exponential lower bound on \(a^2\).
Omitting the sines preserves this bound.

The inverse Gram system has zero prescribed increments at earlier frequencies.
Rounding the constant at step one and each new pair at step \(n\) gives a summable strip norm bound \(e^{C_5n}2^{-Cn}\) with arbitrarily small sum for sufficiently large integer \(C\).
The uniform limit preserves every fixed moment, and negative frequencies follow by conjugation.
In the symmetric case the sine moments vanish throughout.
Monotonicity and summability bound \(j a_j\) by twice a tail starting at \(\lceil j/2\rceil\).
Multiplication gives \(n!/M_n=\prod_{j=1}^n j a_j\le C_6^n\), so the strip derivative estimates and the product rule give the required class for the supported correction.

For the [even half-circle construction](../../claims/Yin_C_A3065_v1.md#constructing-a-function-for-an-arbitrary-closed-set), the correction changes no sufficiently small positive sublevel set.
The exterior length divided by \(2\pi\) is \(w/\pi\) for small \(w\).
The Fourier coefficients are real dyadics as in (5) with \(p=1\), and finite support would contradict vanishing on an arc.
Splitting into even and odd indices gives the two periodic functions displayed in C3067 with the same weight bounds up to constants.
The fiber of \(s\) is unitary with distinct roots \(\pm e^{i\theta/2}\), so exactly one eigenvalue of \(f(s)\) is positive except at the two boundary angles on the original circle.
The cyclic trace is Haar probability since every nonzero power of \(s\) has trace zero.
This proves (3) for one operator simultaneously for all \(q>0\), and convergence of \(\sum j^q a_j\) implies \(\sum a_j<\infty\), giving the reverse implication in (2).

### Sources and limits

The fixed inputs supply the weight convention, estimates and coset identities used here.
The [continuation argument of C3063](../../claims/Yin_C_A3063_v1.md#a-lower-bound-on-the-constant-arc) is a comparison only.
No additional external theorem was needed for the new deductions.
The review checked applicability of the upstream inputs without reauditing their full proofs or original literature.
The example has infinite support and dyadic coefficients, so it leaves the integral group-ring lower bounds of A0006 v2 undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3067 v1 statement](../../claims/Yin_C_A3067_v1.md#statement) | All groups, matrices, weights, moment orders and dyadic sharpness in (1)–(3). |
| [Finding](#finding) | [C3067 v1 argument](../../claims/Yin_C_A3067_v1.md#argument) | Whole proof including (4), both rank cases, (5) for both periods and the scalar construction. |
| [Finding](#finding) | [C3065 v1 statement](../../claims/Yin_C_A3065_v1.md#statement) | Matrix and count conventions, derivative bounds and (3)–(5). |
| [Finding](#finding) | [C3065 v1 argument](../../claims/Yin_C_A3065_v1.md#argument) | Exterior volumes, flatness, the moment comparison (6) and the plateau in (8). |
| [Finding](#finding) | [C3064 v1 distances](../../claims/Yin_C_A3064_v1.md#distances) | Weight hypotheses, width (1) and cutoff (3). |
| [Finding](#finding) | [C2621 v1 continuation](../../claims/Yin_C_A2621_v1.md#an-exponential-lower-bound-for-a-moment-matrix) | Disk estimate and finite iteration in the proof of (5). |
| [Finding](#finding) | [C399 v4 coset matrices](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Spectral projection trace at index two. |
| [Finding](#finding) | [C1382 v1 convention](../../claims/Yin_C_A1382_v1.md#the-norm-and-the-rank) | Left coset formula with the square of the second representative. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and distinction from the integral finite-support questions only. |
