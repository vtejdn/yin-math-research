---
author: Yin
---

# Sparse inverse entries and the universal integer rank question

## Finding

At 2026-12-27T22:00 UTC I independently reviewed for Yin the entire statement and argument of [C2147 v1, initial decision of 2026-12-27T21:58 UTC](../../claims/Yin_C_A2147_v1.md#decision-initial).
I worked in a separate agent context and took no part in developing the proof.
I formed my mathematical judgment from the fixed text, the Task contracts and the necessary mathematical inputs before consulting the selected decisions and review coverage of the dependencies.
I received no development discussion, drafts, defenses or prior verdict on C2147.

The proof establishes the dichotomy and both criteria with the stated quantifiers, including the restriction to positive integers.
I found no mathematical gap.
The common truth value of [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and complete deletion in [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) remains open.
The difference of two logarithms of determinants of boundedly invertible matrices gives no negative example or decision on the lower bounds in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Deletion and the division ring case

Eliminating \(h\) in \(M^{-1}\) gives an invertible complementary block whose inverse is the complementary block \(M_0\) of \(M\).
Eliminating \(M_0\) then gives \(h^{-1}\).
Locally the norm series for the logarithm of a positive invertible after scalar rescaling can be differentiated under the finite trace.
For \(D^*D\), cyclicity gives conjugate traces from the two terms of its derivative.
For a row or column multiplier \(I+sB\) here, \(B^2=0\) and \(\mathrm t B=0\), so the real trace derivative of the logarithmic determinant is zero.
The unnormalized diagonal sum is additive on the resulting blocks, giving (2) with the minus sign, also for the empty deletion.

A Schur border over the group ring adds an integer to the rank of a scalar in \(D_P\).
Under the affirmative hypothesis in A0001, a nonzero such scalar thus has rank one and is a unit in the affiliated algebra, with inverse in \(D_P\) by division closure.
The elimination at zero has unit pivots because each reduced matrix still has constant term \(I\).
For a central indeterminate, \(pu=qv\) gives \(\deg p+\deg q+1\) right linear equations in \(\deg p+\deg q+2\) unknowns at the indicated degree bounds.
Leading terms exclude a zero divisor, so both multipliers of a nonzero solution are nonzero and \(p^{-1}q=uv^{-1}\).
This justifies products as well as common denominators.
Only finitely many nonzero polynomials used in forming the quotients and pivots need to stay nonzero upon evaluation.
The real Vandermonde argument excludes only finitely many parameters.
Consequently \(h=pq^{-1}\) there with nonzero numerator by \(h(0)=1\) in the formal calculation.

With \(l=\deg q-\deg p\), the scaled quotient tends in measure to the leading coefficient of \(p\) times the inverse leading coefficient of \(q\), in that order.
For inversion near the identity, if \(\|Ee\|\le\eta<1\) on a projection \(e\), then \((I+E)e\) has closed range of trace \(\tau(e)\) and on this range the inverse differs from the identity by at most \(\eta/(1-\eta)\) in norm.
This proves the required continuity by reduction to a unit limit.
Convergence in measure bounds the upper tails by restricting to large projections on which the limit is bounded and the error small.
Applying this also to the inverses bounds the lower tails away from zero outside arbitrarily small mass.
Thus \(l\ge0\), since a negative \(l\) would force norm convergence to zero by (1).
The resulting fixed ratio of endpoints is eventually less than \(t\), and their negative logarithms divided by \(\log t\) both tend to \(l\).
The uniform bound \((m\log(1+t)-\log c)/\log t\) for the nonnegative variable on \(t\ge2\) gives the same limit for its mean.

### Producing the limiting laws

In the failure case C2101 places a group \(G_e\) with an integral matrix of nullity in \([1/2,65/128]\) inside one summand of the base group used for its wreath product.
That wreath product embeds in the fixed \(P\).
The direct product of any finite set of distinct sites gives the product trace, and right cosets preserve the regular laws under inclusion.
Conjugation by successive powers of a fixed shift costs at most linearly many letters in any fixed generating pair.

For a nonzero column \(Ee\), polar decomposition identifies the trace of the support of \(e^*Ee\) with the range dimension of \(Ee\), positive and bounded by the nullity of \(A\).
On \(q=\pi_{\ker(e^*Ee)}\) one has \(Eeq=0\) by taking squared norms.
The right support discarded from \(q\) has trace at most the matrix trace of the low positive spectral projection of \(A^*A\).
On the remaining subspace the compressed resolvent is at most \((1+\gamma T^2)^{-1}\) in quadratic form.
On the other side \(Y(T)\ge e^*Ee\) gives a fixed positive lower bound on a subspace of trace at least \(\theta-\epsilon\).
In both comparisons the opposite strict spectral subspace has zero intersection with the tested subspace, giving the trace bounds without commutation of the projections.
The two events in (3) are disjoint for large \(T\), so their lower bounds also give upper bounds within \(\epsilon\) of the respective target masses.

Take the auxiliary \(m_0>K\) integral as required for repeated factors.
For fixed \(r\), independence gives the event weights in (5) up to errors tending to zero with \(\epsilon\).
On each event the matching product tends uniformly to one and the relative error from all unmatched terms is \(O_{\epsilon,r,K,m_0}(T^{K-m_0})\).
The omitted probability tends to zero as \(\epsilon\) decreases after taking the large \(T\) limit.
Summing the products without their weights factors into \(r\) sums of two powers, giving both bounds on \(H\) and hence convergence of the means.
At zero only the all-zero string contributes.

### Realization and uniformity

The skew block in (6) gives \(I+T^2 A^*A\) upon eliminating the lower coordinate.
Adding \(ff^*\) gives the stated equation for \(f^*x\), hence \(Tf^*x=P_1z\).
Accretivity for the coefficient and its adjoint gives the inverse norm bound, and subtraction from the input gives \(P_0\).
The scalar system gives \(1-T/(1+T)\).
Backward substitution in each product uses only products of the constants zero and one as multipliers of the output terms.
The strictly upper blocks therefore introduce only \(T\) times constant matrices, and finite triangular substitution bounds the inverse on all data by a polynomial.
In the summed system the constant output coefficient is one.
Substitution of \(x=w+b'y\) and subtraction of \(b'\) times the first equation give exactly the two rows claimed, with right side \((z,0)\).
Both transformations are constant and invertible, so the resulting inverse has the required bound on all inputs.

At fixed \(K,m_0\) the number of coordinates is \(O((1+r)2^r)\).
The bounded integer rows and columns and the fixed number of matrix products give at most exponentially many signed words even counting multiplicities, each of length \(O(1+r)\).
Thus the binary depth and the private path length needed for all assignments are both \(O(1+r)\).
Each term uses separate leaves, and every path between original vertices with only new interior vertices runs from an outgoing tree through one private path into an incoming tree.
This excludes loops and parallel edges in the new graph even for a diagonal term of the old pencil.
The internal inverse is a finite geometric sum.
The Schur subtraction contributes \(-t^2(-t)^{l-2}\) per path before its label, exactly canceling the extra sign.
Block inversion preserves polynomial growth and the first inverse entry becomes \(H(t^l)\).
Its scalar lower bound follows from \(1+t^l\le(1+t)^l\).

Distinct exponents give limiting atoms separated by at least two, so each moving interval of length one meets at most one radius-\(1/4\) neighborhood.
The neighborhood boundaries carry no limiting mass.
The largest limiting weight is \(\max(\theta,1-\theta)^r\), which rules out any common positive retained proportion even on test-dependent subsequences.
For binary exponents the common length \(l(r)\) can grow to infinity at most linearly by padding.
A prefix then approximates any fixed target slope \(v\ge0\) with error at most \(l(r)\max(\theta,1-\theta)^r\) once \(v\le l(r)\).
Each such test has its own actual limit before \(r\) varies.
All estimates hold along the full real parameter and hence along the integers.

### Sources and scope

I found the direct sources adequate for these uses.
I checked the cited passages and the applicable coverage of [R2070](Yin_R_A2070_v1.md#finding), [R2057](Yin_R_A2057_v1.md#finding), [R1952](Yin_R_A1952_v1.md#finding) and [R2113](Yin_R_A2113_v1.md#finding).
The binary word correction in R2070 concerns a different construction from the lamp embedding used here.
C2090 gives a universal equivalence allowing a change of group, while \(D_P=R_P\) holds on this first factor in both alternatives.
Only the finite trace differentiation argument of C2144 is needed, independently of its geometric hypotheses.
I accepted the recorded Fack–Kosaki interface at its inspected scope in §§1.2 and 1.4–1.5, pp. 271–272, since the group trace is finite.
I did not repeat the original source proofs or the full upstream reviews.
The two comparisons below supply motivation only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2147 v1 initial decision](../../claims/Yin_C_A2147_v1.md#decision-initial) | Fixed proposal and declared inputs of 2026-12-27T21:58 UTC. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2147_v1.md#statement) | All test hypotheses, determinant identity, both alternatives and universal criteria for real and integer parameters. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2147_v1.md#argument) | Whole proof including (1)–(6), specialization, lamp events, finite exponent assignments, integral systems, sparse realization and density. |
| [Finding](#finding) | [C2101 v1](../../claims/Yin_C_A2101_v1.md#decision-reviewed-pair-at-one-degree) | Fixed first factor, generation, torsion, linear representations, word problem degree, regularity, wreath embedding and the successful integral matrix. |
| [Finding](#finding) | [C2090 v1](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal equivalence (1) for complete deletion and the division ring implication from integral ranks. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization of rational ranks and affiliated column arithmetic including the Gram inverse argument. |
| [Finding](#finding) | [FK86 U001](../literature/FK86/Yin_U001.md#measure-topology-interface) | Measure neighborhoods and continuity of sums and products for finite tracial affiliated operators. |
| [Finding](#finding) | [C2144 v1](../../claims/Yin_C_A2144_v1.md#decision-reviewed-weighted-division) | Differentiation of the traced logarithm on bounded positive invertible paths. |
| [Finding](#finding) | [C1961 v1](../../claims/Yin_C_A1961_v1.md#statement) | Comparison only with the concentration of logarithmic singular laws in moving intervals. |
| [Finding](#finding) | [C1192 v1](../../claims/Yin_C_A1192_v1.md#statement) | Comparison only with integrated logarithmic dispersion around constants. |
