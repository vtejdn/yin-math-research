---
author: Yin
---
# Finite sections and the mass at a singular substitution point

## Finding

At 2026-12-24T00:25 UTC an isolated agent for Yin independently checked the full [C1514 proposal](../../claims/Yin_C_A1514_v1.md#decision-initial) dated 2026-12-24T00:23 UTC, including both examples.
The reviewer had no part in developing the proof and received the proposal and its mathematical inputs without development discussions, defenses or prior verdicts on the proposal.
The argument passes at the stated scope, taking the indicated results of C1512 and C1513 as premises.
This finding covers their applications here and leaves their own proofs and any Task completion outside its scope.

### Kernel dimensions and logarithms

At stage \(j\) the complementary output of degree zero vanishes.
Shifting this complementary part down leaves the shorter section and a last \(p_j\) coordinate.
Projection onto the shorter section has the full last coordinate as kernel within the range module, since the last input acts there by \(B^{[j]}(0)\) with final support \(p_j\).
This gives the increment \(\delta_j\) even for a nonclosed Hilbert space range and for length one.
The translated full multiplication matrix in C1512 has rank at least \(nh\) and its input trace is \(nh\).
Deleting \(d\) output blocks therefore bounds the sum of all increments by \(dh\).
Each extracted factor contributes exactly \(\delta_j\log s\) to the full logarithm, so the upper estimate (4) holds for each fixed number of steps.

For (5), the polar isometry of \(W\) carries its initial support onto \(p\) and preserves the inherited trace.
Multiplicativity on the initial corner applied to the positive square of \(VW\) gives the claimed sum of omitted-zero logarithms, including when \(\mathcal P(W)=-\infty\).
For \(p=0\) the omitted integrals vanish.
Intersecting the upper spectral projections of \(V^*V\) with \(p\) loses at most \(a_n\) in trace, so the integral for \(Vp\) dominates the integral over the lowest \(nh-a_n\) units for \(V\).
Both multiplications preserve rank, and the two losses together are at most \(a_n\log(s^{1-n})\).

The cyclic replacement changes only the first \(\min(d,n)\) output rows of blocks.
Intersecting with the kernel of this difference bounds the discrepancy of singular tail masses by \(dh/n\) after normalization.
For a cutoff at \(-K\), the omitted integral divided by \(n\) is at most the normalized clipped integral plus \(K a_n/n\).
The latter error vanishes for fixed \(K\), so continuous spectral convergence followed by decreasing the cutoff proves (6).
The uniform norm bound also bounds \(L_*\) above.
Thus \(f(1)\) is finite and the required regular \(w\) exists before any use of the companion identity.

### Companion and tensor substitution

The companion formula allows both scalar and tensor inputs without any finiteness assumption on \(c_w(T)\).
The companion logarithmic moment controls the positive part in the circular average.
The elementary affine mean in (7) includes equal coefficient moduli, since the boundary singularity of \(\log|1-u|\) is integrable and its mean is zero by radial approximation.
The inequality \(1\le |1+w\lambda|+|\lambda|\) gives the stated positive lower bound for the maximum.
In the variable \(\log s\), the secants from zero have slopes between zero and one and converge to the indicator of \(\{-1/w\}\).
Denote the mass of this atom by \(m\).
Dividing (4) and (6) by the negative \(\log s\) and passing to the limit gives \(a_n\le m\le a\) for each fixed \(n\).
Hence \(m=a\), with no stabilization assumption.
Off the atom the integrand decreases as \(s\) decreases, and its integral is bounded below by \(L_*-\ell(B(w))\).
This proves the finite limit and infimum in (1).

At the atom the affine factor is \(z/w\), whose Brown logarithm is \(\ell(T)\).
Elsewhere the normalized factor has logarithm at least \(-c_0(T)\) after Brown integration, directly by C1513 (1).
The two positive logarithmic moments control the positive part of the double integral.
The finite reduced limit controls the remaining constant term, giving (2) with the cost on exactly \(dh-a\) units, including either endpoint.

### Examples and sources

In the shift example the last vector determines the others by successive powers of \(J_j\), giving dimension \(\min(n,j)\) before normalization.
The increment is \(\sum_{j>n}2^{-j}/j>0\), and summable domination gives limit one.
The absolute first nonzero Gram coefficient is a positive integer, including the empty product for the zero matrix.
Consequently each component's negative logarithmic part is bounded by its positive part, at most \(n\log 2\) in normalized component trace.
This justifies the weighted sum and the lower bound.
The identity summand halves all nullities and leaves the logarithmic lower bound valid.

The cited source scopes suffice.
HS07 U001 records multiplicativity including zero determinant, and rescaling a nonzero corner trace multiplies every logarithm by its mass.
The comparisons with C534 (5) for pencils and C565 (1) for fixed trimming agree with their statements.
Neither comparison assumes that trimming by the varying kernel mass has the fixed-trim limit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1514 statement](../../claims/Yin_C_A1514_v1.md#statement) | Full scalar rank, subsequential lower bound, limiting nullity, finite reduced limit and tensor inequality. |
| [Finding](#finding) | [C1514 argument](../../claims/Yin_C_A1514_v1.md#argument) | All steps (3)–(7), atom identification, substitution, strict increase and fractional limit. |
| [Finding](#finding) | [C1512 initial](../../claims/Yin_C_A1512_v1.md#decision-initial) | The scalar translation lower bound for one variable at full rank, as a premise. |
| [Finding](#finding) | [C1513 initial](../../claims/Yin_C_A1513_v1.md#decision-initial) | The cost in (1) and the companion identity (3) with inherited trace, as premises. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity for the bounded factors and support corners. |
| [Finding](#finding) | [C534 (5)](../../claims/Yin_C_A0534_v1.md#bounds-and-the-limit-at-zero) | Comparison with the square pencil estimate only. |
| [Finding](#finding) | [C565 (1)](../../claims/Yin_C_A0565_v1.md#the-limit-and-exponential-thresholds) | Comparison with the fixed-trim limit only. |
