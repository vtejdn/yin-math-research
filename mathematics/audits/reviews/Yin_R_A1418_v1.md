---
author: Yin
---
# Third-power divisibility and the test by a divided row

## Finding

At 2026-12-23T19:11 UTC I independently checked the full [statement](../../claims/Yin_C_A1462_v1.md#statement) and [argument](../../claims/Yin_C_A1462_v1.md#argument) of C1462 v1 through its [initial decision](../../claims/Yin_C_A1462_v1.md#decision-initial).
I was the reviewing agent in a separate context and took no part in developing the proof.
I received the fixed proposal and checked its mathematical prerequisites at the points of use, without proposer discussions, defenses or prior findings on this submission.

All the displayed estimates, the sufficient conditions and the example at termination follow.
I checked the corrected wording before (4) at 2026-12-23T19:12 UTC.
It presents (4) as an additional bound, which resolves the sole wording issue without changing the estimates or their proof.
For \(s=0\) the separate bound \(N\) remains available, and (4) can even give less than (1).
For instance, take \(N\ge3\), an ordered infinite cyclic group with generator \(g>1\), the \(2\times2\) matrix with every entry \(1\), and \(\psi=(1+\pi g,-1-\pi g)\).
Then \(\psi T=0\), \(y=1\) and \(e=1\), so the right sides of (4) and (1) are \(2\) and \(3\), respectively.
For \(s\ge1\), (4) is at least as strong as (1).

### The common right action

In C1421 the largest label of a nonzero product by a nonzero residue polynomial is the image of the input's largest label under a strictly increasing bijection.
For a polynomial supported in \(M\) with unit constant this bijection fixes \(1\), so the inverse preserves both cuts at \(1\).
Lifting on the same support identifies each successive layer with the corresponding residue space, including on each cut.
Consequently the finite lifting argument of C1453 applies to these scalar operators on any right order, without its division ring hypotheses.
The inverses commute with reduction by uniqueness.

Right actions of polynomials are faithful as seen on the identity monomial.
Thus solving for row \(j\) using \(\psi_j^{-1}\) leaves a row \(i\) nonzero modulo \(\pi\) whenever \(\bar T\ne0\).
In the order of application, \(T_{id}^{-1}T_{ic}\) sends column \(d\) to column \(c\) in both rows and hence in \(rT\).
Cancelling \(\pi^q\) on outputs loses exactly \(q\) levels of available precision, since its kernel on \(E_N\) is \(\pi^{N-q}E_N\) and inputs lift.
At precision one (6) for \(c=a\) forces both \(\bar W_d\) and \(\bar T_{ia}\) to be nonzero.
The change of pivot is therefore legitimate, and \(W_a^{-1}W_c\) preserves the two cuts at precision \(N-q\).

For any pair of columns, including pairs omitting \(a\), expand each column as a multiple of \(B_{*,a}\) plus its error from (7).
The term with no error vanishes.
In every remaining term one factor has valuation at least \(N-q\) and the other at least \(s\), since even the errors are differences of columns divisible by \(\pi^s\).
This proves (3) for \(B\ne0\), and all minors vanish for \(B=0\).
With \(r\) on \(M\), the row \([W]_1\) and the retained row also satisfy (7).
Scaling the replaced row by \(\pi^q\) thus gives zero minors modulo \(\pi^N\), equal there to the original minors times the specified unit of \([r]_1\).
Choosing an original row for \(q=0\) covers \(s=0\).

### Precision and denominators

The left order puts a unit in \([t]_1\) and makes \(tT\) divisible by \(\pi^e\).
At \(e=N\), a row replacement gives full precision directly.
For \(e<N\) and \(\bar T\ne0\), either \(tT/\pi^e\) passes the test with \(r=t\), or \([t]_1 B\) has valuation at least \(e+1\) in each entry.
The other row supplies \(s\), proving (4) and giving (1) for \(s\ge1\).
If a common factor \(\pi^f\) is removed with \(0<f<N\), the two lower bounds after restoring it are
\[
  \min(N+f,3+2f),\qquad
  \min(N+f,\min(e,N-f)+1+s+f).
\]
They imply the stated bounds since \(\min(e,N-f)+f\ge e\).
The case \(f=N\) follows from divisibility of both rows.

At trivial stabilizer the scalar factors in [C1448](../../claims/Yin_C_A1448_v1.md#the-determinant-estimate) at earlier subtractions cancel as in C1449, leaving \(\log|\Delta|\) at rank two with the summed trace.
At rank one the nonzero integer leading coefficient gives the sign.
For \(N=N_l>0\) the translated relation has second entry \(1\) and the determinant of constants is \(l^N\Delta\).
Subtracting \(N\) from (1) gives the claimed local loss, and \(N_l=0\) gives integrality directly.
The reduced denominator bound yields (5), including the fourth-power-free case.
The two cited coset tests apply with their respective hypotheses, since translation conjugates the subgroup and transports the order.
In the example, \(x_j>x\) places every \(x^{-1}x_j\) above the identity in both translated orders.
The extra entry \(1\) cannot change the chosen maximum, and any term beyond it has valuation at least \(N_l-1\).
Thus (4) gives full precision.

### Sources and limits

The cited claims supply the interfaces used here, including the scalar division argument attributed in [C1421](../../claims/Yin_C_A1421_v1.md#division-at-a-moving-largest-label) to Dubrovin via Bergman, Theorem 11.
I found no missing source for the steps in C1462.
I checked the cited uses against the local arguments and accepted results, without a new audit of the underlying literature or the entire prerequisite proofs.
The application concerns terminating instances and makes no determination of general termination or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1462_v1.md#statement) | All two-column minors, the divided-row and normalized-relation bounds, both ranks at termination, the prime tests and the example, including the corrected wording before (4). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1462_v1.md#argument) | Entire proof from finite scalar actions through change of pivot, passage to the quotient, determinant bounds, common factors and the denominator application. |
| [Finding](#finding) | [C1421](../../claims/Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Scalar right division over the residue field and the leading bijection on an arbitrary right order. |
| [Finding](#finding) | [C1449](../../claims/Yin_C_A1449_v1.md#decision-reviewed-prime-divisibility) | Left normalization, translated primitive congruence, Ore coset criterion and logarithmic estimate for terminating integral input. |
| [Finding](#finding) | [C1454](../../claims/Yin_C_A1454_v1.md#decision-reviewed-subgroup-lengths) | Prime omission under the order and Hughes-free subgroup hypotheses after translation. |
| [Finding](#finding) | [C1453](../../claims/Yin_C_A1453_v1.md#decision-reviewed-valuation-lift) | Finite filtration argument for scalar actions and their restrictions to the two support spaces. |
