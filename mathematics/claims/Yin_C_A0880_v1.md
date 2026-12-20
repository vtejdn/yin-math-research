---
author: Yin
---

# Equivariant factorization into measurable operators and an invariant Hilbert norm

A continuous linear map from a space of type two to a tracial algebra of measurable operators becomes Hilbert space valued after multiplication by a fixed weight on both sides.
At positive exponents below two we obtain one density for the sum of left and right multiplication.
Both assertions respect group symmetries.

## Statement

### Two factorizations

Let \(B\) be a real or complex Banach space of Rademacher type two with constant \(T_2\), meaning
\[
           \mathbb E\Big\|\sum_i\epsilon_i x_i\Big\|^2
                         \le T_2^2\sum_i\|x_i\|^2
\]
for all finite lists and independent uniform signs.
Let \(\pi\) be an action of a group \(G\) by bounded linear automorphisms of \(B\), with \(P=\sup_g\|\pi_g\|<\infty\).
Let \(G\) act on a von Neumann algebra \((\mathcal M,\tau)\) with faithful normal tracial state by trace-preserving star automorphisms \(\theta_g\), also acting on the measurable operators.
Take a linear map \(u\) satisfying \(u\pi_g=\theta_g u\).
Use the underlying real spaces for a real domain.

1. For a continuous \(u:B\to L^0(\mathcal M)\) in the topology of convergence in measure there is a positive contraction \(w\in\mathcal M^G\) with zero kernel such that
   \[
                         V x=w u(x) w
   \]
   defines a bounded equivariant map to \(L^2(\mathcal M)\).
2. For \(0<p<2\), if \(u:B\to L^p(\mathcal M)\) is bounded with bound \(M\), there is a **single** faithful density \(f\in L^1(\mathcal M^G)\), bounded below by \(c_p I\) for \(c_p>0\), and a bounded equivariant map \(V:B\to L^2(\mathcal M)\) with
   \[
         u(x)=\frac{f^{1/p-1/2} V x+V x f^{1/p-1/2}}2,\qquad
                   \|V\|\le C_p P T_2 M .                          \tag{1}
   \]
   Here \(\tau(f)=1\) and the constants depend only on \(p\).

Conversely each factorization gives continuity into the specified target.
If \(\mathcal M^G=\mathbb C I\), the map in part 1 already takes values boundedly in tracial \(L^2\).
In (1) with a Hilbert domain and the trivial group one can take \(T_2=P=1\), in particular when \(0<p<1\).
This gives a single-density conclusion to compare with the averaged estimate in [PR17, Section 3](../audits/literature/PR17/readme.md#yin), here for a faithful normal tracial state.

### When the action admits an invariant Hilbert norm

For a space \(B\) of type two and a linear group action by bounded automorphisms, without assuming the uniform bound in advance, the following are equivalent.

- There is an invariant Hilbert norm equivalent to the Banach norm.
- For some \(\mathcal M,\tau,\theta\) as above, there is an equivariant linear topological embedding \(u:B\to L^0(\mathcal M)\) with the measure topology.

Under the embedding hypothesis the invariant Hilbert norm can be taken to be \(\|w u(x) w\|_2\) for the given embedding.
The ambient algebra may be noncommutative, and there is no restriction on the cardinality of \(G\) or separability of \(B\).
The scalar invariant-weight comparison is [AMTT20, Theorem 3.5 and Remark 3.18](../audits/literature/AMTT20/readme.md#yin).

## Argument

### Testing the whole orbit by signs

Take the invariant family
\[
                 \mathcal F=\{u(\pi_g x):\|x\|\le1,\ g\in G\}.
\]
For \(a_i=u(\pi_{g_i}x_i)\) from this family and any probability vector \(\lambda\), the sign sum is the image of
\[
                 Z=\sum_i\epsilon_i\sqrt{\lambda_i}\,\pi_{g_i}x_i,
                 \qquad \mathbb E\|Z\|^2\le P^2 T_2^2.              \tag{2}
\]
If \(u\) is continuous into the measure topology then the image of its unit ball is bounded in measure.
For a fixed trace tolerance use a ball about zero mapped to singular tail below that tolerance at threshold one, then rescale.
For any \(A>0\), the trace tail of the random sum at \(s\) in the product algebra is bounded by
\[
                P^2 T_2^2/A^2+
                \sup_{\|x\|\le1}\tau(1_{(s/A,\infty)}(|u(x)|)).
\]
Indeed the first term bounds the probability of \(\|Z\|>A\), and the rest uses the bound on the ball of radius \(A\).
This is uniform boundedness in measure, first choosing \(A\) and then \(s\).
The [random sign test of C876](Yin_C_A0876_v1.md#decision-reviewed-random-tests) gives an injective positive contraction \(v\) with bounded Hilbert sizes of \(v a v\) for all \(a\in\mathcal F\).
Apply [C877](Yin_C_A0877_v1.md#decision-reviewed-equivariant-cuts) at a single index with \(q=2\) and the same ambient algebra to obtain the fixed \(w\).
The formula for \(V\) is linear, bounded and equivariant.
The converse uses
\(u(x)=w^{-1}V x w^{-1}\), since convergence in \(L^2\) implies convergence in measure and multiplication there is continuous.

For positive \(p<2\), (2) gives
\[
                  \mathbb E\|u(Z)\|_p^p\le (M P T_2)^p
\]
by scalar concavity at \(p/2\).
The left side is exactly the \(p\)-th moment of the sign sum.
By [C878](Yin_C_A0878_v1.md#decision-reviewed-pointwise-comparison), the corresponding free circular moment is at most three times as large for this same list and these same weights.
Apply [C879](Yin_C_A0879_v1.md#testing-mixtures-of-lists) to all one-entry lists from \(\mathcal F\).
Its bound \(K\) is at most \(3^{1/p}M P T_2\).
The invariant density obtained there gives (1) for every \(x\) in the unit ball with the claimed bound after adjusting \(C_p\).
For a general \(x\) use rescaling.
The preimage in tracial \(L^2\) is unique by the spectral corner argument of C879, so rescaling and linear combinations give one linear map \(V\).
For each \(g\), \(\theta_g V x\) and \(V\pi_g x\) solve the same equation because \(f\) is fixed.
This proves equivariance.
The converse follows from the [product and sum estimates in C879](Yin_C_A0879_v1.md#estimates-in-the-reverse-direction).
When the fixed algebra consists only of scalars the injective \(w\) is a positive scalar, proving the additional assertion.

### Transferring the topology

Let \(u\) be an equivariant embedding as in the statement.
The ambient measure topology has an invariant neighborhood basis at zero given by bounds on singular tails at positive thresholds.
Continuity of the inverse on the image gives an invariant neighborhood whose preimage lies in the unit ball of \(B\).
The preimage contains a ball of positive radius by continuity of \(u\).
Translating that ball stays inside the unit ball, proving uniform boundedness of the action.
Part 1 now applies.
If \(V\) were not bounded below there would be unit vectors \(x_n\) with \(V x_n\to0\) in \(L^2\).
Then \(u(x_n)\to0\) in measure by the converse argument, contradicting continuity of the inverse.
The equivalent norm \(\|V x\|_2\) is invariant by equivariance and trace preservation.
It is a Hilbert norm by completeness and the Hilbert inner product on the target.

### Realizing a Hilbert norm

Conversely endow \(B\) with the invariant Hilbert norm.
We use the [full Fock construction of NS06, Section 7](../literature/pdf/NS06.pdf#page=120).
Its Proposition 7.18 treats a finite basis and a generated \(C^*\)-algebra.
We give the tracial von Neumann algebra argument without a separability assumption.
Write \(H\) for the underlying real Hilbert space and \(\mathcal K\) for its complexification.
On the full Fock space over \(\mathcal K\), including the vacuum vector \(\Omega\), take
\[
                     s(x)=\ell(x)+\ell(x)^*\qquad(x\in H),
\]
where \(\ell(x)\) tensors by \(x\) on the left.
The von Neumann algebra generated by these self-adjoint operators has a faithful normal tracial vacuum state.
Indeed all vacuum moments are sums over noncrossing pairings of products of real inner products, by expanding and matching each removal with the last added unremoved first letter.
They are cyclically invariant by rotating the pairings, since the real inner product is symmetric.
This makes the vector state tracial by separate weak continuity.
The analogous operators adding and removing on the right commute with all \(s(x)\), since the only possible two vacuum contributions to the commutator cancel by real symmetry.
Their polynomial orbit of the vacuum spans a dense subspace by induction on tensor length, hence the vacuum is separating.
Normality follows from the vector state construction.

For real \(B\) take \(u(x)=s(x)\).
For complex \(B\) take \(u(x)=(s(x)-i s(ix))/\sqrt2\), which is complex linear.
Both maps have Hilbert size \(\|x\|_H\) in \(L^2\) by the vacuum calculation, and operator norm at most \(2\sqrt2\|x\|_H\).
For unit vectors the tail above \(1/2\) is thus at least \(3/32\) by splitting the second moment.
Consequently convergence to zero in measure forces convergence to zero in \(H\), while the norm bound gives the forward continuity.
Each orthogonal action on the underlying real space extends to the complexification and acts on tensor powers, fixing the vacuum and implementing trace-preserving automorphisms of the generated algebra.
These actions intertwine \(u\) because the original action is linear over the domain field.
This proves the embedding assertion.

## Current assessment

[Selected decision](#decision-reviewed-equivariant-factorization)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:22 |
| status | open |
| reason | Check the single-density implication for maps, the no-moment version and the equivalence with invariant Hilbert norms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform group actions on spaces of type two, equivariant linear maps to tracial measurable operators and positive moment spaces, and arbitrary actions in the embedding criterion. |
| argument | [Argument](#argument) | Random signs of orbit images, the free comparison and uniform density, uniqueness, continuity in measure in both directions and a tracial Fock model. |
| dependency | [C876](Yin_C_A0876_v1.md#decision-reviewed-random-tests) | Sign tests and symmetric weights in measure. |
| dependency | [C877](Yin_C_A0877_v1.md#decision-reviewed-equivariant-cuts) | Passage to a fixed weight for one term at exponent two. |
| dependency | [C878](Yin_C_A0878_v1.md#decision-reviewed-pointwise-comparison) | Third part applied to signs to bound the circular moment. |
| dependency | [C879](Yin_C_A0879_v1.md#testing-mixtures-of-lists) | Invariant faithful density for one-entry lists, Hilbert uniqueness and product bounds. |
| support | [PR17](../audits/literature/PR17/readme.md#yin) | Context for the Hilbert case and the distinction from the averaged estimate. |
| support | [AMTT20](../audits/literature/AMTT20/readme.md#yin) | Comparison with scalar measurable functions and the type two extension. |

### Decision reviewed-equivariant-factorization

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:27 |
| status | proved |
| reason | The type two bound controls all sign mixtures in measure or in the chosen positive moment. Descent and uniqueness give equivariant factorizations, and the invariant norm is equivalent exactly as required by the embedding. The Fock model realizes the converse. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform group actions on spaces of type two, equivariant linear maps to tracial measurable operators and positive moment spaces, and arbitrary actions in the embedding criterion. |
| argument | [Argument](#argument) | Random signs of orbit images, the free comparison and uniform density, uniqueness, continuity in measure in both directions and a tracial Fock model. |
| dependency | [C876](Yin_C_A0876_v1.md#decision-reviewed-random-tests) | Sign tests and symmetric weights in measure. |
| dependency | [C877](Yin_C_A0877_v1.md#decision-reviewed-equivariant-cuts) | Passage to a fixed weight for one term at exponent two. |
| dependency | [C878](Yin_C_A0878_v1.md#decision-reviewed-pointwise-comparison) | Third part applied to signs to bound the circular moment. |
| dependency | [C879](Yin_C_A0879_v1.md#testing-mixtures-of-lists) | Invariant faithful density for one-entry lists, Hilbert uniqueness and product bounds. |
| support | [PR17](../audits/literature/PR17/readme.md#yin) | Context for the Hilbert case and the distinction from the averaged estimate. |
| support | [AMTT20](../audits/literature/AMTT20/readme.md#yin) | Comparison with scalar measurable functions and the type two extension. |
| support | [NS06](../literature/pdf/NS06.pdf#page=120) | Section 7 for the standard full Fock model, with the indicated extension proved here. |
| review | [R837](../audits/reviews/Yin_R_A0837_v1.md#finding) | Independent check of both directions at both targets, the singleton use of C879, the invariant Hilbert norm and the arbitrary-dimensional Fock construction. |
