---
author: Yin
---

# Uniform singular tails and determinant bounds for free group expressions

## Finding

At 2026-12-24T19:04 UTC I found the full statement of [C1745](../../claims/Yin_C_A1745_v1.md#decision-initial) proved by the submitted argument, including the restriction on the polynomial list.
I reviewed the proposal dated 2026-12-24T19:03 through its initial decision as an isolated agent with no role in developing the proof.
I read the statement and argument, then the invoked mathematical inputs, without development discussions, defenses or prior findings on this proposal.

### Continuity and the two tails

The small norm and small rank decomposition in C1504 applies in finite matrix corners with the summed trace.
Taking adjoints preserves both bounds, and the singular count comparison gives weak convergence with total mass equal to the input size.
For a convergent sequence of square units with unit limit, the polar factors are unitary, so the inverse laws are the reciprocal laws.
The limsup of the mass in \([0,\epsilon]\) is bounded by the limiting law's mass there, which tends to zero as \(\epsilon\downarrow0\).
The finitely many exceptional indices also have zero kernel.
This justifies uniform truncation of the varying left factor in the inverse difference, since the rank of the discarded product cannot increase.
The open positive half-line gives lower semicontinuity of the rank, and C1744 gives integrality for every subexpression.
Thus full square rank is an open condition at each inversion, and exact rank \(r\) is relatively closed in \(U_r\).

On the positive singular spectrum the two integrands in \(E\) are
\[
        \frac{t^2}{x^2+t^2},\qquad \frac{t^2x^2}{1+t^2x^2}.
\]
The kernel subtraction removes exactly \(n-r\).
Each integrand is at least \(1/2\) on its respective tail, including both contributions of an atom at \(x=t=1\).
The integrands decrease to zero and vary uniformly in \(x\) on compact positive scale intervals.
Weak convergence with fixed kernel mass therefore gives continuity at each positive scale, and monotonicity and compactness give uniform decay on each compact set of fixed rank.
At rank zero \(E=B=0\) and \(D=1\).

### Weights, powers and effectivity

For \(h\ge a>0\) each allowed sign list imposes only closed tests \(f=0\), \(f\ge a\) or \(f\le-a\) inside a bounded closed ball.
This remains true on simultaneous zero sets and requires only the domain and exact rank tests.
For \(h_*\) the distance condition keeps the closed bounded set inside \(U_r\), where relative closedness gives compactness at exact rank.
If the complement is empty the norm bound alone suffices.
Only \(h_*\) needs a positive lower bound on an arbitrary compact set of constant rank.
Splitting at \(w=a\) leaves a contribution at most \(2na\) to the tail supremum from small weights.
The corresponding bound for the normalized difference is \(a\).

For each resulting one-variable graph the product of nontrivial sign polynomials vanishes throughout, since a graph contains no open ball.
After removal of the common scale power the specialization at zero is nonzero as a polynomial.
If the function tends to zero, the specialization has a zero of order \(l\ge1\) at \(Y=0\).
Its value on the graph is \(O(t)\), giving \(Y^l=O(t)\).
For the growth bound, dividing the polynomial identity by \(Y^{d-1}\) at \(Y\ge1\), where \(d\) is its degree in \(Y\), bounds \(Y\) times the absolute leading coefficient by a constant.
That coefficient has finite order at zero.
These arguments also cover a zero envelope under the empty-domain convention.

On a compact set of fixed rank, integrating the first bound against \(ds/s\) bounds the clipping error by \(O_K(t^\alpha)\).
Subtracting the fixed kernel contribution leaves a continuous clipped integral, hence \(D\) is continuous and positive there.
This justifies the finite maxima over the finitely many compact rank sets and the uniform decay of the normalized difference for weights bounded below.
With \(m=\min(w(u),w(v))\), the bound on the normalized difference gives
\[
   |D(u)-D(v)|\le 2C_1C_2m^{-j-1}\|u-v\|^{\gamma'}.
\]
The mean value theorem bounds the logarithmic difference by this quantity times \(C_1m^{-j}\).
Thus \(N=2j+1\) suffices for these two bounds, and the minimum exponent works for both weights by using the determinant bound directly at distances above one.

### Inputs and limits

C1744 supplies the positive omitted-zero determinant and the resolvent trace with precisely the parameters and trace used here.
The cited Coste unit verifies rational coefficient elimination for real first-order formulas.
This covers distances, finite supremum values, rational powers on nonnegative arguments and the tests using \(2E\).
Enumeration consequently terminates without a definability assumption on the logarithm or the tail masses.
The constant on an arbitrary compact set depends on its lower bound for \(h_*\).
I found no missing substantive source input at this scope.
I used the accepted source unit without re-auditing the elimination algorithm and checked the project prerequisites at their invoked interfaces.
The introductory comparisons supply no premise, and this finding makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1745_v1.md#statement) | All three estimates, common exponent, polynomial list, effectivity and compact sets of fixed rank. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1745_v1.md#argument) | Entire proof from inversion continuity through the two weights, scalar envelopes, clipping and effective bounds. |
| [Finding](#finding) | [C1744](../../claims/Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Rational descriptions of domain, integer ranks, positive determinant and resolvent trace for variable scalar inputs. |
| [Finding](#finding) | [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Measure convergence, product continuity and singular law comparison in the truncation argument. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective elimination over the rationals for the parameter tests and bounds. |
