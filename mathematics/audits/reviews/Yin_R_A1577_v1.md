---
author: Yin
---
# Independent review of the two edge resolvents of a stable letter

## Finding

At 2026-12-24T09:07 UTC I found the full statement of [C1617 v1](../../claims/Yin_C_A1617_v1.md#decision-initial) proved as submitted, including the examples and the sharpness assertions.
I reviewed the proposal dated 2026-12-24T09:05 UTC as an isolated agent for Yin with no role in developing the proof.
I read the statement and argument through the initial decision, then checked the invoked mathematical inputs.
I received no development discussion, defense or earlier review of the proposal.
This finding covers the Claim alone.

### Differentiation and order

Balancing over \(\mathcal B_+\) kills both derivatives of the edge relations, including the difference between \(u^*b\otimes u\) and \(u^*\otimes bu\).
Testing the trace rule against arbitrary elements of \(\mathcal B_+\) gives zero expectation for the suffix starting at a marked \(u\) or the prefix ending at a marked \(u^*\).
Thus every marked term of a reduced word vanishes after applying \(\Pi\).
The extra term in the product rule for \(Lu^*\) is \(-Lu^*\otimes1\), which gives the required sign in (7).
The balanced quotient seminorm controls \(\Pi\) and the outer actions.
The summable bounds on the differentiated geometric series justify both inverse rules for each fixed \(s>0\) without assuming closability.

In \((\partial F)u^*\) the second factor of the first term is \(uRu^*\), whose positive edge expectation is \(C\) by trace pairing.
The product is therefore \(AC\) in that order.
In \(\partial S\) the corresponding factor is \(uF^*\), giving \(AD^*=DA\).
Both \(A\) and \(C\) dominate \((\|T\|^2+s^2)^{-1}I\), so the similarity to \(H\) is valid.
The bound \(H-H^2\le I/4\) follows by completing the square.
Compressing \(q\le2s^2A\) with \(p^{1/2}\) and using \(\|Y^*Y\|=\|YY^*\|\) permits the next compression of \(p\le2s^2C\) with \(A^{1/2}\).
The same norm identity and \(sW\le q\) give \(WpW\le sW\), with the endpoint \(s\) included in \(W\).

### Reversal and sharpness

Trace duality transports \(E_+(S)\) to \(E_-(R)\) under (4), also after a real shift.
In the centralizing case sign reversal preserves both centering conditions and every shortening relation, so the trace Hilbert space construction acts on the generated algebra.
In the tensor product example, absorbing an edge term between equal signs leaves a nonzero power of the circle coordinate.
Amalgamated freeness gives zero expectation for the resulting alternating centered terms, also after expanding the two vertex factors at the ends.

If \(A=C\) at just one parameter, \(D\) commutes with \(A^2\) and hence \(A\).
Thus \(D=H\), and the conditional variance bounds for \(Fu^*\) and \(S\) give \(D=D^2+s^2A^2\le A\).
For \(s\ge1\), \(0\le D\le A\le I/2\), so joint functional calculus for the increasing function \(x-x^2\) on \([0,1/2]\) gives the second branch of (3).
The reciprocal circle integral has squared denominator \((c^2+s^2-1)^2+4s^2\).
Minimizing over \(c^2\ge0\) verifies both optimal constants and their agreement at \(s=1\).

### Spectral and group consequences

At all parameters the trace estimate gives a vanishing kernel by faithfulness and an exponential tail for \(\log^-|T|\).
This controls the limit at zero in the integral of \(s\tau(R)\le1/2\).
For \(X=I\) the stated arc mass is asymptotic to \(r/\pi\), also for Brown probability by normality.
The regularized logarithm in this example has derivative \(1/\sqrt{4+s^2}\), so its error too has linear order.

The Brown formula applies to both bounded operators \(T\) and \(Y=u^*(X-zI)\).
On a circle of radius \(t>0\), the positive logarithm is bounded by an integrable constant plus \(\log^+|w|\), and the scalar logarithmic mean is \(\log\max(t,|w|)\), including \(|w|=t\).
This justifies integration of the negative part even before knowing (6).
Concavity after adding a positive scalar and decreasing to zero bounds the mean increment by \(t/2\).
At \(t=er\) the integrand \(\log(t/|w|)\) is at least one on the closed disk of radius \(r\).
Phase rotation preserves the trace by reduction, so the potential of \(Y\) at \(-1\) equals its entire unit circle mean, which is nonnegative.
This last step uses no reversal.

The two signs in the HNN example agree with [C839's loop construction](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph), with \(\theta_0\) the negative copy and \(\theta_1\) the positive copy.
Centering commutes with separate weak approximation of the coefficients and with taking matrix entries.
If the minimum letter length among conjugates is positive, successive copies of a minimizer cannot cancel across their ends, ruling out finite order by the same word rule.
The flip and reversal send the defining relation to \(u^*(1,g)u=(g,1)\).
The flip takes \(a\otimes a^*\) to its adjoint.
Passing to the summed trace scales the trace integrals and the potential's Laplacian by \(n\).

### Source scope

I found the source identifications sufficient for these uses.
I checked the HNN construction and group trace argument at the cited scope and used the existing inspection of Haagerup and Schultz, Theorem 2.7, pp. 7–8, for the potential identity with a tracial state.
I did not re-audit the original proof of that theorem.
[C923's two projections](../../claims/Yin_C_A0923_v1.md#the-two-kernel-projections) give a comparison of differentiation methods only.
The present proof establishes its own identities in the balanced tensor product.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1617_v1.md#statement) | All hypotheses and conclusions (1)–(6), pointwise and simultaneous equality conditions, optimality, examples and trace conventions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1617_v1.md#argument) | Full proof from (7) through the inverse expansions, noncommutative inequalities, symmetry, spectral and potential estimates and group applications. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Single loop orientation, reduced words and the regular group trace. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U002.md#affiliated-brown-probability) | Theorem 2.7 at statement and applicability depth for the two bounded operators and their circle averages. |
| [Finding](#finding) | [C923](../../claims/Yin_C_A0923_v1.md#decision-reviewed-coarse-extension) | Comparison with the two kernel projections and the differentiated inverse, without relying on a closable derivation here. |
