---
author: Yin
---

# Independent review of the moving reflection in C3061 v1

## Finding

At 2027-01-02T09:24 UTC an isolated agent for Yin reviewed the complete statement and argument of C3061 v1.
The reviewer took no part in proof development and received the fixed mathematics and contract listed below, with no proposer discussion, prior findings or assessments.
I find all four assertions proved with the stated quantifiers.
The constants in (1) can be fixed before the positive sequence is chosen.
Atomlessness is asserted for the constructed functions, while the nonflatness test also holds for every limit.

### Amplitude, comparison and regularity

For \(r>0\) a sufficiently late summand of \(b\) is positive.
For \(r\le4^{-j}\) the surviving tail is bounded by \(2^{-j-3}\epsilon_j\), and \(1-\cos(\theta-\pi)\le 2^{-2j-3}\) on \(E_j\).
In the disk of (3) the continued argument \(z\) satisfies \(\operatorname{Re}(1/z)\ge 2/(9t)\).
Maximizing \(t^{-n}e^{-2/(9t)}\) gives the claimed uniform derivative bound.
The summable coefficient majorant works in every derivative norm.
At a zero of a coordinatewise limit each surviving summand has zero jet by nonnegativity and the cutoff formula.

In the first reflection the actual \(W,b_*\) and positive root coincide at the two arguments.
With \(W,b_*\) held fixed, periodicity and simultaneous symmetry make the odd part of \(H\) vanish on both sets of multiples of \(\pi\).
The mixed derivative estimate therefore bounds it by \(O(\eta)|\sin\theta\sin\phi|\).
The exponential on the bounded real range preserves the resulting two-sided comparison.
The swapped term covers the other strict region.
Integrability of \(B(s_\pm)\) and of \(\log|\sin t|\) over one period gives property 2, since the boundaries and the sine zeros have measure zero.

The disks in C2621 retain their bounds for independent \(|b_*|\le1\), since the extra background factor is bounded there.
Subtracting the background leaves the decaying factor \(w\), also after Cauchy differentiation on the smaller parameter disk.
In (5) the parameter factorial cancels in Taylor coefficients, and the two angle factorials leave at most \(2^m\) at angle order \(m\).
The increment orders sum to \(n-m\), so their factors cost at most \((C n)^{n-m}\) after division by their factorials.
Counting ordered compositions and restoring the final factorial gives \((C n^2 h(n))^n\) and preserves the zero boundary jets.
Taking \(n\) a small constant times \(\sqrt{N/h(N)}\), rounded down for large \(N\), makes the integration by parts bound geometrically small in \(n\).

### Rounding both signs

On the path in C2621 the arguments \(1+\cos\zeta-4^{-k}\) stay uniformly in the right half-plane, including in a common tube.
The bounded single-valued sum for \(b\) and the continued \(w\) return unchanged.
Thus the disk estimates apply to the two determinations with the same \(P,Q\).
The initial disk integration bounds the fourth power of the inner supremum by \(e^{Cn}a_0^2\).
The fixed number of continuation steps keeps a positive power of \(a_0\).
The absolute determinant of the two rows is \(2|\sinh(\Psi_+-\Psi_-)|\), bounded below because the common amplitude cancels and the root gap is at least two before the \(O(\eta)\) error.
Propagation of \(P,Q\) alone and their squared norm of at least \(1/2\) now imply (6).

The variation of \(\psi\) is \(w(e^\psi P-e^{-\psi}Q)\).
Pairing the two differentiated moment lists with the coefficients of \(P,Q\) supplies the second factor \(e^\psi P-e^{-\psi}Q\), giving the quadratic form in (6).
The complex increment uses the old exponent and independent parameters, so the strip estimate controls its full norm.
Two linear variations bound the moment Hessian by \(e^{C_{14}n}\) on the specified ball.
The two radius inequalities ensure summable increments and contraction with factor at most \(1/2\).
The Euclidean rounding error is \(O((1+n)2^{-C_{15}n})\), within the allowed displacement for large fixed \(C_{15}\).
The zero mode enters at step one, and every mode enters by step \(N\), so the preserved dyadic denominators divide \(2^{CN}\) for an adequate common integer \(C\).

### Slices and limits

Outside the stated exceptional slices the endpoints \(\{\theta,-\theta\}\) and \(\{0,2\theta\}\) are disjoint.
The first reflection comparison and simultaneous symmetry exclude an identically zero active term.
On an interval with neither term active, the trigonometric difference has nonzero amplitude \(2b(\theta)|\sin(\theta/2)|\).
With one term active a constant identity extends on its entire active arc.
With two active it expresses one term near its endpoint by functions analytic across that endpoint.
In either case the zero endpoint jet forces vanishing on the active arc, a contradiction.
Each level consequently has zero length on almost every slice, so integration gives atomlessness.
On \(E_j\), \(\cos\theta\le-\cos(1/4)<\cos(2\pi/3+0.30)\), below both comparison cosines, leaving only the difference bounded by \(2b(\theta)\).

The common derivative bounds give subsequential convergence of every jet on the compact torus.
Coordinatewise selection and local holomorphic compactness on the two-sheeted domain identify the limit by the same formula.
At a zero of its amplitude the background jets reduce to those in C2709 (4), whose period argument covers polynomial factors and arbitrary real frequencies.
At a positive amplitude the least surviving coefficient derivative eliminates all differentiated background factors.
On the imaginary axis the highest surviving index then dominates, since its collected leading frequency gives at least \(e^{-Cy}\) in modulus and the next lower power loses a factor \(\exp(-b(\theta)\cosh y)\).
This excludes a flat background test.
In \(x>y\) each fixed first-angle derivative of the test is analytic in the second angle.
A flat point would propagate every mixed derivative to a finite endpoint with \(x=y\), even at \(\theta=0\), contradicting the background test.

### Source and task scope

The cited fixed inputs suffice for the uses checked here.
I found no missing substantive external input in the new argument.
This review covers applicability of the cited portions, without a separate audit of the upstream claims or their sources.
The construction supplies no group-ring realization or determinant conclusion resolving the A0006 v2 contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3061 statement](../../claims/Yin_C_A3061_v1.md#statement) | All four properties, uniformity in the sequence and scope of the closure assertion. |
| [Finding](#finding) | [C3061 argument](../../claims/Yin_C_A3061_v1.md#argument) | Full construction, estimates, rounding, moving reflection and nonflatness for all limits. |
| [Finding](#finding) | [C2621 argument](../../claims/Yin_C_A2621_v1.md#argument) | Weight, integrability, analytic disks, background transcendence and estimates used from (3) through (6). |
| [Finding](#finding) | [C2708 statement](../../claims/Yin_C_A2708_v1.md#statement) | Definition of exponential polynomials and the no-flat-point hypothesis. |
| [Finding](#finding) | [C2709 argument](../../claims/Yin_C_A2709_v1.md#argument) | Equation (4) and its proof for the unperturbed analytic background. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only, with no completion finding. |
