---
author: Yin
---

# Independent review of spectral pairing for the subtracted volume in C2967 v1

## Finding

On 2027-01-01T22:06 UTC, an isolated agent for Yin who had no part in developing the argument checked the entire [statement](../../claims/Yin_C_A2967_v1.md#statement) and [argument](../../claims/Yin_C_A2967_v1.md#argument) of C2967 v1.
The initial inputs were the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the cited mathematical inputs and the applicable rules.
The reviewer received no development discussion, author defense or prior assessment of this proof and used no earlier review findings.

**Mathematical conclusion.**
The stated bounds, approximation at each fixed \(n\), diagonal choices and scalar enlargement hold for \(q\ne1\) under the [table and volume conventions of C2966](../../claims/Yin_C_A2966_v1.md#statement).
The result matches one scalar difference with unrestricted multiplicity.
It supplies neither joint operator approximation nor a lower bound for the omitted-zero logarithm in A0006.

### Regular trace and source use

At fixed \(n\), the common interval \([\kappa_n,R]\) from [C2951 (4)](../../claims/Yin_C_A2951_v1.md#comparing-the-volumes) justifies the [trace differentiation in C1192](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction).
The segment second derivative is nonpositive and the endpoints have equal trace logarithms, giving \(G_n\ge0\).
The same power series works on the positive congruence path with generator \(-\tfrac12\log A_0\), since the path and its inverse are bounded on the parameter interval.
The change in trace logarithm of \(A_0+B_0\) is \(-\tau\log A_0\), which gives (4) with the stated \(\log 2\).

I checked the published FK86 page images for [Proposition 2.2, p. 274](../../literature/pdf/FK86.pdf#page=7), [Corollary 2.8, p. 278](../../literature/pdf/FK86.pdf#page=11) and [Theorem 4.2(iii), p. 286](../../literature/pdf/FK86.pdf#page=19).
I accept these statements for this application without auditing their proofs.
Both factors and the product are bounded and measurable, the normalized trace has mass one, and \(f(x)=\log(1+x^2)\) is increasing with \(f(0)=0\) and \((f(e^u))''=4e^{2u}/(1+e^{2u})^2\).
Unitary conjugacy preserves the law and taking the inverse square root reverses it, so the two singular functions are \(a(t)^{1/2}\) and \(a(1-t)^{-1/2}\) almost everywhere, including for atomic laws.
The theorem at endpoint one therefore bounds \(2G_n\) by the integral of \(\log((x+y)/(2y))\) for \(x=a(t),\,y=a(1-t)\).
Averaging with the reversed integral gives \(\tfrac12\int\log(1+p(x,y))\), hence \(G_n\le B_n(1)\).

### Simultaneous moments and phases

For each positive \(r\) outside the defining subgroup, failure of universal convergence supplies a fixed \(\delta_r>0\) on a subsequence of arbitrarily small errors.
Adjoining a trivial copy replaces the real normalized moment by \(1-\|L^r-I\|_{2,D}^2/4\) in terms of the original matrix.
It lies in \([0,1-\delta_r^2/4]\).
The [tensor argument of C2439](../../claims/Yin_C_A2439_v1.md#a-uniform-amplification) thus works directly with real moments.
For each finite list choose the exponents first, then make the sum of the factor errors counted with these exponents arbitrarily small.
Telescoping bounds each product error by this sum, whereas normalized moments multiply.
Exhaustion gives the zero moments off the subgroup and the definition gives moments one in the limit on the subgroup.
Negative moments follow by conjugation and [Fejér approximation in C710](../../claims/Yin_C_A0710_v1.md#localization-on-compact-sets) gives weak convergence to the required uniform law.

Repetition permits even multiples of \(m\) growing without bound.
For finite \(q\), keeping \(2k\) points per root costs a vanishing fraction by rounding the smallest arc count down to an even integer and shrinking the arcs sufficiently slowly.
The offset \(qk\) in this list moves by \(\lfloor q/2\rfloor\) or \(\lceil q/2\rceil\) roots, giving the squared half-chord \(\beta_q\) in the limit.
For the circle, each fixed even partition has convergent arc frequencies and shifting by half the arcs gives squared half-chords tending uniformly to one as the mesh decreases.
The leftover count is even in both constructions.

### Compression, realification and errors

The [real spectral splitting of C2870 v2](../../claims/Yin_C_A2870_v2.md#spectral-intervals-of-trace-one) applies to \(K_n^{\oplus d}\) in the auxiliary free product, including splitting a real eigenspace at a cutoff.
Its summed trace has mass \(D=md\), so a unit of trace has mean \(b_i\) on the indicated interval.
The reducing projections \(P_i\) satisfy \(P_iK_n^{\oplus d}P_j=0\) for \(i\ne j\), giving the zero off-diagonal entries before taking identity coefficients.
The [full approximation of C2919](../../claims/Yin_C_A2919_v1.md#removing-a-diagonal-ambiguity-in-the-orthogonal-approximation) works for any such free product in size \(D\ge5\).
Taking identity coefficients contracts the square norm and conjugation costs at most \(2R\) times the orthogonal approximation error.
Trace differentiation bounds the resulting change in \(g(A,L)\) by \(\|A-A_*\|_{2,D}/\kappa_n\), uniformly in \(L\).

After simultaneous unitary conjugation write \(z=|\lambda-\mu|^2/4\).
On each pair the determinant of the average is \(xy+z(x-y)^2/4\), giving (6).
Realification doubles both the sum of logarithms and the dimension, preserves the normalized square errors and uses the real compression \(A\oplus A\) from \(W\oplus W\).
The pair sum has weight \(1/(2D)\) per pair before doubling.
Reflection of the step function of cell means counts each pair twice, producing the factor \(1/4\) in \(B_n\).
Convergence at continuity points of \(a\) and boundedness on the fixed positive interval justify integration and disposal of the exceptional fraction.

Trivial summands give zero gain and rational proportions interpolate the single gain before tensoring, including the case \(B_n(\beta_q)=0\).
For this tuple [C2966 (2) and its transfer](../../claims/Yin_C_A2966_v1.md#transfer-to-small-arithmetic-difference) apply with \(B=L^*AL\).
The [scalar tensor calculation](../../claims/Yin_C_A2961_v1.md#shifted-real-volumes) has mean zero for the half-log variable by equality of determinants, giving the error \(\log(R/\kappa_n)/(4\sqrt N)\).
Choose \(N\) first at this precision.
The [simultaneous approximation of C2962](../../claims/Yin_C_A2962_v1.md#simultaneous-approximation) then allows arbitrarily many suitable copies with operator error \(a\) and index sum at most \(9|\mathcal E|(N-1)C/D'\) in the final dimension \(D'\).
Here \(C\) is fixed after choosing \(a\), each test has length at most three, and the multiplication error changes by at most \(3a\).
The changed conjugate differs by at most \(2Ra\), so the averaged volume and constant-path volume per factor change by at most \(Ra/(2\kappa_n)\) and \(Ra/\kappa_n\), respectively.
For the latter bound, interpolate one tensor position at a time as in C2961 (8) with lower bound \(\kappa_n\).
With the repeated word and final dyadic \(L'\), the identity columns of \(s^{-1}W^{\oplus b}L'\) give exact transport.
This proves (1) without imposing a common rate in \(n\).

### Diagonal choice and enlargement

At each \(n\) the target \(\min(G_n,B_n(\beta_q))\) gives the positive part in (2) up to arbitrary error with \(N\ge\max(2,n)\).
The ratio \((1+p)/(1+\beta_qp)\) increases weakly up to \(1/\beta_q\) and \(p\) is largest at the extreme pair of the interval.
This proves (2) and (3), including \(\beta_q=1\) and the minimum \(\beta_3=3/4\).

At scale \(c\) the extra regularized block is exactly \(c^2I_m\) and occupies the upper half of the spectral law because the old block is bounded by \(R\).
Consequently \(v'(K_n')+B_n'(\beta_q)\ge\log c-\tfrac12\log2-\gamma_q\), which dominates \(v'(J_n')\le\tfrac14\log R+\tfrac12\log c\) as soon as \(c^2\ge4R/\beta_q\).
Thus (1) applies at each fixed \(n\) with target \(G_n'\).
Along the diagonal this means \(g_N-G_n'\to0\), allowing the targets themselves to diverge when \(\mathcal P(Y)=-\infty\).
The added unaveraged join is \(2c^2I_m\), preserving the join hypothesis, and the unnormalized omitted-zero logarithm adds exactly \(m\log c\).

**Source conclusion and limits.**
The cited source and fixed mathematical inputs cover the uses above.
I found no missing proof step or unresolved source use in C2967 v1.
I checked the upstream arguments for applicability at the indicated passages without undertaking separate whole-proof reviews of those claims or a completion audit of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2967 v1 statement](../../claims/Yin_C_A2967_v1.md#statement) | All hypotheses and conclusions, including the two limit regimes and the scalar enlargement. |
| [Finding](#finding) | [C2967 v1 argument](../../claims/Yin_C_A2967_v1.md#argument) | Whole argument, with the regular spectral inequality, phase construction, compression, realification, interpolation, transfer, error bounds and source applicability. |
