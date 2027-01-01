---
author: Yin
---

# Independent review of the Pfaffian denominator estimates in C2899 v1

## Finding

At 2027-01-01T09:26 UTC an isolated agent for Yin reviewed the entire [statement](../../claims/Yin_C_A2899_v1.md#statement) and [argument](../../claims/Yin_C_A2899_v1.md#argument) of the 1 January version.
The reviewer had no part in developing the proof and received the fixed mathematics, the specified upstream inputs, the two source inspections and access to the relevant local PDF passages.
No prior verdict on this Claim, development discussion or author defense was consulted.
The upstream Claims were taken as inputs and checked for applicability.
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) was used to delimit the conclusion.

I find (1)–(4) supported, as well as the class-sum assertion, the approximation bound in (5) and the comparison of scalar estimates.
The proof of strict real norm growth in (5) works for torsion-free groups.
It invokes torsion-freeness beyond its stated scope for the general string, with a specific issue at two described below.
I would withhold acceptance of the whole argument as written.
This objection concerns a reason given in the proof and supplies no counterexample to the estimate.

### Completed paths and finite approximations

Freeness on ordered vertex pairs gives the exponent difference up to a common change of lift.
Antisymmetrization allows halves, and the change in the doubled form under new lifts has a factor \(\alpha\), so wedging with \(\alpha\) kills it.
This proves lift independence, including vanishing on repeated vertices, and the second deletion vanishes.
The Pfaffians of the doubled entries are integral.
At each fixed length \(t\), a weight containing an increment outside a chosen finite set is bounded in \(p\)-adic norm by the tail supremum times \(\max(1,\|E\|)^{t-1}\).
The increment list determines at most one lift orbit, and minors of the undoubled form in degree \(2m\) have norm at most \(|2|_p^{-m}\).
Thus the sums admit the regroupings in the deletion argument even at two.
The nonempty retained tuple has trivial stabilizer, and for first deletion the substitution \(u=gh_0\) combines the last and first factors in that order.
The last-column signs in (8.2) of the September source sum to one, with the constant minor at \(m=1\) evaluated by the total mass.
This yields \(2q_m=q_{m-1}\) and the final odd-length alternating sum gives \(2^m q_m=\lambda\).

I read the finite integral \(D\) in (2) as a matrix over \(\mathbb ZG\), as required by the displayed integral lattice.
For coefficients merely in \(\mathbb Z_p\) one would have to extend that lattice to \(\mathbb Z_p\).
Termwise congruence preserves the valuation because \(s>\ell\).
Rotation of the undeleted odd list makes every signed deletion equal in the sum, giving the full factor \(t\).
The first deletion uses \(D^2\) in the closing slot.
Its \(D\) part vanishes by even-length rotation in rational coinvariants, and the remaining slot lies in \(p^s\mathbb ZG\) entrywise.
The integral projection onto the face orbits of \(K\) preserves the divisibility, including when orientation reversal kills a generator in the lattice.
Pairing with \(p^dL\) gives precisely \(d\ge s+v_p(t)-\ell\).

For fixed \(D\), the support steps and generators give a fixed degree bound, and the free graph action, connected top supports and finite orbit condition meet Theorem 2.1.
The rational cocycle extends to complex coefficients, so it kills the rational kernel of the boundary, giving a rational primitive by linear extension.
For \(t=p^r\) odd, at least one rotation orbit contributes with valuation at most \(\ell\).
Its size \(p^b\) and integral weight leave detector valuation at most \(\ell-b\).
Distinct vertices force the shift by \(p^b\) to have face cycles of length \(p^{r-b}\), and preservation of the top orientation transports the boundary signs.

### Cyclic configurations

The simultaneous shift on lifts means \(h_{i+1}=ch_i\) for one \(c\in J\), so \(c^t=g\).
The powering example has this property since \(h^{-1}gh=g^t\) and \(c=hgh^{-1}\).
Freeness on vertices implies that translates of the orbit are identical or disjoint, allowing the averaged cone on the full orbit simplex to descend.
Its boundary homotopy gives a primitive of loss at most \(r\) on restriction.
Contraction of \(z_m\) gives \(\omega^{[m]}\) since each vertex occurs once at each end of the edge sum.
Each matching stabilizer acts freely on its \(m\) edges and permutes even blocks without sign.
The orbit lengths are thus divisible by \(p^{r-v_p(m)}\).

In the block Pfaffian, pairing across the two halves removes identical indices from each half.
The relative all-cross sign on \(2m\) indices is \((-1)^m\), cancelling the sign of \((-z)^m\).
The top pairing at even \(t\) vanishes by the sum-zero dimension bound.
The block determinant then gives \(F^2=\det(I-z\Omega B)\).
The lift law makes \(B-B^0\) skew circulant, with zero antipodal entry for even \(t\).
On sum-zero vectors the wraparound differences of \(B^0v\) give the same three coefficients \(1,2,1\) as in the interior.
The full circulant contributes \(4^i\) on constants while \(X^i\) induces zero on the quotient.
This proves (7), and symmetry of the Laurent power with value \(4^i\) at one makes \(b_i\) even.
Consequently halving the trace series preserves the claimed congruence modulo \(t\) even for \(p=2\).
In (8) the factorial count gives \(v_p(m d_m)\le r-1\), so the recurrence determines the valuation before division by \(m\).
This yields (3) and the strictly positive lower bound (4).

The odd-prime choices have no carries on doubling and the second loses at most one power from \(m\).
In the dyadic example the binary ones occupy positions \(0,j,\ldots,r-2\), giving \(r-j\).
The missing-vertex count bounds the required step size, and \(D^2\log D/\sqrt{2m}=O(j\,2^{-2j})\) for \(r\ge8j\) in the fixed-group example.
The strict volume comparison is asymptotic in \(j\).
Repeated powering conjugacy shortens the added steps and the cyclic gaps sum to \(t\).
These examples impose no identification with the paths of an idempotent.

### String estimates and the gap in (5)

The stated position and prime allow C2616 in the original support group.
The zero-trace hypothesis in C2531 gives injectivity of \(A=I-T\) and \(I-T^2\), and hence finite-column injectivity of \(N\) as used here.
Augmentation and the identity coefficient give total class mass \(k\) and identity mass zero.
This forces an infinite-order class in the torsion-free case.
Odd-prime integrality and the additional dyadic condition are distinguished correctly.
For the rational approximation, \(Y\ne0\) by augmentation, so \(NDY\) has a nonzero integer coefficient, divisible by \(p^{s+v_p(D)}\) since \(NE=0\).
Submultiplicativity gives the first bound of (5).

In [the second norm estimate](../../claims/Yin_C_A2899_v1.md#the-cost-of-the-real-comparison), the proof attributes \(x^{-1}y\ne y^{-1}x\) to torsion-freeness.
The statement conditions the infinite-order class assertion on torsion-freeness but places no such hypothesis on (5).
C2531 (1) and C2616 both allow arbitrary discrete groups.
For \(u=x^{-1}y\) of order two, the Gram term of the proposed column is \(2-u-u^{-1}=2-2u\), so divisibility by two alone gives no contradiction.
The missing justification is local to this case.
Indeed the already available injectivity of \(A\) excludes that column because \((x-y)(1+u)=0\) and \(1+u\ne0\).
This observation identifies how the stated range can be recovered, but the fixed argument explicitly relies on the unassumed group property.
An independent recheck of a revised argument should cover this step and its consequences for the strict norm and the scalar comparison.

Once every squared column norm is at least four, \(\mathrm t a\ge k\) follows.
The positivity of \(I-T^2\), integrality and zero trace give equality of the first two moments of \(a,b\) by C2529 (1).
If \(b\le I\), faithfulness forces \(b=I\) and then \(a=I\), contradicting \(\varepsilon a=0\) for the finite matrix.
The weighted coefficient norm dominates the regular operator norm, and positivity gives \(\|b^q\|=\|b\|^q\).

### Sources and limits

The cited source statements, normalizations and locators support their indicated uses.
I checked the September 2026 edition at Theorem 2.1, pp. 6–7, (3.5)–(3.6), p. 10, and the path and detector formulas on pp. 22–28.
I accepted Theorem 2.1 as an input without repeating its geometric proof.
I checked the October 2026 edition on pp. 3–6, 22, 25 and 32 for the norm, Pfaffian identity, hypotheses and numerical comparison.
Its \(n+1\) coefficient factors would cost \(D^{n+1}\) on direct clearing, giving \(Q_R D M(Y)<1\) for contraction of that bound.
The stated lower requirements on \(R\) follow using \(S\ge1\), and \(n>10\beta_{b_*}\ge10R^{100}\) follows from the scale choice.
The real trace formula requires exact idempotence.
I did not re-audit the curvature theorem or the literature search.
The cited passages supply no denominator bound for these rational primitives or extension of trace vanishing to the completion.
The Claim resolves neither determinant bound in the Task contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2899 v1 statement](../../claims/Yin_C_A2899_v1.md#statement) | All quantifiers and conclusions of (1)–(5), including the string scope objection. |
| [Finding](#finding) | [C2899 v1 argument](../../claims/Yin_C_A2899_v1.md#argument) | Whole proof, (6)–(8), source use and the unsupported torsion-freeness invocation in (5). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope comparison only. |
| [Finding](#finding) | [C400 v1 path argument](../../claims/Yin_C_A0400_v1.md#the-path-argument-with-an-arbitrary-linear-trace) | Finite path identities and change of coefficients. |
| [Finding](#finding) | [C2529 v1](../../claims/Yin_C_A2529_v1.md#statement) | Equal singular laws in (1) at zero trace. |
| [Finding](#finding) | [C2531 v1](../../claims/Yin_C_A2531_v1.md#statement) | String hypotheses, augmentation and support group. |
| [Finding](#finding) | [C2531 v1 kernel argument](../../claims/Yin_C_A2531_v1.md#what-an-infinite-string-would-imply) | Injectivity at zero trace. |
| [Finding](#finding) | [C2616 v1](../../claims/Yin_C_A2616_v1.md#statement) | Completed idempotent, norm, trace, annihilation and finite-column injectivity. |
| [Finding](#finding) | [C2617 v1](../../claims/Yin_C_A2617_v1.md#statement) | Powering conjugacy and its dyadic qualification for context. |
| [Finding](#finding) | [September source inspection](../literature/Ope26g/Yin_U001.md#the-complete-support-proof-mechanism) | Theorem 2.1 and Sections 7–8 in the 24 September 2026 edition. |
| [Finding](#finding) | [October source inspection](../literature/Ope26h/Yin_U001.md#real-curvature-estimate) | Scalar estimate and parameters in the 5 October 2026 edition. |
