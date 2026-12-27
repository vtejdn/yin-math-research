---
author: Yin
---
# Reduced words, matching graphs and the obstruction to lifting a binary kernel

## Finding

At 2026-12-27T17:09 UTC a separate agent for Yin independently checked the entire statement and argument of [Yin_C_A2105_v1, initial decision of 2026-12-27T17:07 UTC](../../claims/Yin_C_A2105_v1.md#decision-initial).
I had no role in developing the proof and received no development discussion, draft, defense or earlier review verdict on it.
I formed my mathematical assessment from the fixed text, the [original question](../../tasks/Yin_T_A0001_v1.md#contract) and the necessary mathematical inputs before checking the selected decisions and review findings for the supporting Claims.

**Mathematical assessment.**
The argument proves the statement at its stated scopes.
The occurrence graph exclusion allows the amplitudes to depend on the whole realization.
On the collected edges the general conclusion is concentration, with stronger obstructions to lifting the specified binary vector.
The test for unrestricted regular kernels remains conditional on finding a nonzero complex kernel and leaves the original question open.

### The trace and the path count

Dividing the doubling map by \(\sqrt2\) gives a rectangular isometry over the group von Neumann algebra.
Cyclicity of the summed trace therefore gives the original nullity for the image projection, with no factor of two.
A nonzero kernel has positive trace by faithfulness.
The two identities \(Jz=z\) and \(Cz=-z\) imply \(L^m\pi=\pi\), hence (4) by taking the product with the adjoint.
The block from \(a\) to \(b\) has successive factors \(-C_{\bar t_i,t_{i-1}}\) with translations multiplying on the left.
A nonvanishing term has no adjacent inverse letters.
At fixed \(a,b\), different surviving letter sequences of length \(m\) would give a nonempty reduced relation of length at most \(2m\) if their endpoints agreed.
Thus the trace groups coefficients exactly as in (3), and in the separated case the sum of products with their adjoints iterates (2) starting from the identity.
This proves the finite test and the exponential estimate by the spectral radius bound.

For the centered simplex the unique dependence forces a common entry on the doubled list.
Invariance makes it constant on right cosets of \(H_0=\langle g_t:t\in T\rangle\), giving trace \(1/|H_0|\) for a finite subgroup and zero for an infinite one.
Extending the partial translations to permutations preserves every prefix of a path from the center within the chosen radius, also for inverse steps.
This verifies the finite group example.

Reversal bijects the summands over each pair of corresponding group sites, so collection commutes with the equations over both fields.
For the converse the prescribed actual edges are closed under reversal, allowing the missing entries to be set to zero.
For (6), the equal words cost at most \(nM_m\).
For a fixed prefix and current letter \(s\), the map \((u,v)\mapsto u^{-1}v\) is injective on the ordered suffix pairs in question by splitting at the midpoint.
The first complete path maps its possible starts injectively to starts for this reduced word.
Cauchy–Schwarz thus gives the suffix bound
\[
 n B_{2j}(X)\Big(\sum_{u,v}\|A_s(u)\|_{\rm HS}^2\|A_s(v)\|_{\rm HS}^2\Big)^{1/2}
 \le n B_{2j}(X) M_j .
\]
Summing the squared prefix norms costs \(M_{m-j}\), also for the empty prefix since \(M_0=\sum_t\dim E_t\).
The triangle inequality followed by Cauchy–Schwarz gives precisely (6).

### Exceptional labels

The normalized block row times its adjoint is bounded by \(\sigma I\) since \(\mathcal PF=F-I\).
Writing \(b,b'\) for the two dart weights, one has
\(a_x\ge b+\sigma^{-1}b'\) and \(b'\ge(b+b')/(1+K)\).
The reversed inequality at the other end gives exactly the constant in (7).
Each edge, including a loop, accounts for two dart weights.
Integrating internal edge counts gives the sum of endpoint minima.
Levels containing more than \(\eta n\) vertices contribute at most \((q/2)\sum_x\min(a_x,a/(\eta n))\), and \(\sum_x\sqrt{a_x}\le\|z\|_1\).
This gives (8).

Write \(R=\limsup_j(\limsup_n B_{2j})^{1/j}\).
Under (9) and strictness, choose \(\rho(\mathcal P)<\theta<1\) with \(\theta R<1\) and then \(\max(1,R)<r<1/\theta\).
Taking the upper limit in \(n\) first bounds the coefficient in (6) by \(O((\theta r)^m)\).
Zero spectral radius also gives eventual vanishing by nilpotence.
Consequently the last term of (8) divided by \(a>0\) tends uniformly to zero since \(a\ge\|z\|_2^2/K\).
Absorbing half the left side proves (10).
On a compact strict family the inverse defining \(F\) and the resolvent on the chosen circle are uniformly bounded, so one can choose common \(K,\sigma,c\) and then \(\beta<1/c\).

For each fixed radius, bounded degree keeps both neighborhoods of the merged occurrences and their images of size \(o(n)\).
All other starts have unchanged readability, and internal edges away from multiple labels lift.
This justifies applying (10) directly to the collected equations.
A unit doubled solution gives \(\|E\pi E\|\ge\kappa\).
Translation invariance and (3) in the separated range give diagonal block trace \(M_m\) for \(L^m L^{m*}\).
Positivity bounds every block norm by this trace.
If at most \(D\) blocks occur per restricted row and column, Cauchy–Schwarz gives squared norm at most \(D^2M_m^2\).
Propagation uses \(yx^{-1}\) because translations act on the left.
This proves (11), including the zero-kernel alternative for \(M_m=0\).
The logarithmic choice of \(m\) keeps \(2m\) strictly below the girth and gives the claimed power of \(n\).

### The conditioned law

For the additional match, excluding edges incident to the two radius-\(l_n\) balls costs \(O(q^{l_n+1})\) choices.
A short cycle using both switched edges would require either a short connection between the two balls' centers and the distant endpoints or a forbidden short detour around a removed edge.
The output and the desired match determine the two switched edges, giving the claimed reciprocal bound.
With \(r=\lceil\beta h\rceil\) and small enough \(\eta\) all successive denominators are at least \(p_*n/2\).
The binomial bounds give \((en/h)^h(C h/n)^r\), summable to \(o(1)\) over \(1\le h\le\eta n\) by the stated split.

For bounded exposures the sum of positive excesses over the uniform partner law is \(o(1)\).
Two fixed-length explorations from independent uniform starts encounter an already seen vertex with probability \(o(1)\).
Otherwise reduction leaves the next outgoing dart fresh whenever it exists.
The first and second moments of \(N_w/n\) therefore tend to the indicated product and its square.
Summing the squared limits over finitely many words gives (13).
The limiting \(B_{2j}\) have upper exponential rate at most \(\rho(W)\) in \(j\) by the matrix power formula with exponent \(2j-1\) and the square root.
Choosing one finite \(m\) per tolerance before taking \(n\) large proves the assertions in probability, also after \(o(n)\) identifications in probability.
In the triangle example a given letter belongs to the full triple with conditional probability \(3/5\), and the row sums are \(1/2\) and \(2(3/5)^2+(14/5)^2/33<1\).
The fully present simplex has the stated equality and constant solution.

### Source checks and application

I found the source coverage adequate for these uses.
I checked the selected decisions and reused [R75](Yin_R_A0075_v1.md#whole-argument-finding) for the matching construction, [R71](Yin_R_A0071_v1.md#whole-argument-finding) for the collision estimate and [R77](Yin_R_A0077_v1.md#whole-argument-finding) for the endpoint counts.
With the trivial quotient and \(2v^2\mid n\), the two sides are independent before conditioning and their joint girth event factors by side.
The allowed \(c_0\) satisfies \(c_0\log q<1\).
Connectedness and torsion-freeness hold with conditional probability tending to one.
Uniform prescribed-root separation over the finitely many types and Markov's inequality give \(o(n)\) ambiguous occurrences in probability.
Inverting forward labels preserves collisions and converts right transport to the required left transport.

For the marked girth I accept [MD26, arXiv:2611.04599v1, Definition 3.3 and Lemma 3.5](../../literature/pdf/MD26.pdf#page=10) and [Lemmas 4.2–4.3 and Proposition 4.4](../../literature/pdf/MD26.pdf#page=13) at statement and applicability depth, without a new audit of the source proofs.
The original two-sided model is the equal-size model of §3.3, with fixed roots and the required pattern-free event at \(L=\lfloor c_0\log n\rfloor\).
A shortest reduced relation is cyclically reduced, and its minimal capped picture has an immersed inner boundary of length at least \(L\).
Hence \(L\le H_0\le16|W|/(13\epsilon)\), as used in L54.
Inverting each rose generator preserves reduced lengths.

The [OpenAI paper of 23 September 2026, §2.1](../../literature/pdf/Ope26f.pdf#page=4) gives the exact type counts.
The weight choice also occurs in [its Lemma 2.1](../../literature/pdf/Ope26f.pdf#page=5) for the dominating turn matrix.
On the first side the mixed conditional frequency is exactly \(p\), so the larger \(3p/2\) is valid.
The two upper bounds for \(Wf\) are respectively below \(0.994\) and \(4.28\), giving strict contraction relative to \(f\).
Line intersections make all the binary sums even and singleton labels ensure nonvanishing after collection.

The \(8259\) real Fourier rows have squared column norm \(8259/16516\).
Unit normalization gives off-diagonal squared Gram row sum \(16516/8259-1<1\).
The consecutive complex powers give nonzero Vandermonde minors after column rescaling.
Dividing the parity-rounded columns by the common multiplier makes them converge to the normalized columns, preserving all finitely many minors and strictness simultaneously.
The prescribed left inverses make the transition blocks unchanged by this common scaling.

A bounded integral lift has \(\ell^1\) norm at least \(n-o(n)\) and squared \(\ell^2\) norm \(O(n)\), contradicting the vanishing normalized ratio.
With every maximal minor nonzero an active site requires at least \(8260\) nonzero darts, hence at least \(\lceil8260/131\rceil=64\) preimages.
This excludes the specified lift at singleton sites regardless of coefficient size.
Distinct reduced paths of length at most \(m\) from a fixed active site have distinct endpoints when the marked girth exceeds \(2m\), giving the asserted branching bound.
Every active edge has a distinct lift within the preimage of the active set.
That preimage has size \(o(n)\), so the small-set bound gives the claimed average lower bound \(4130/\beta\).
The existence of other solutions on repeated labels remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2105_v1.md#statement) | Entire nullity test, deterministic and probabilistic graph conclusions, binary kernel and restrictions on complex solutions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2105_v1.md#argument) | Complete proof through (14), examples, compact uniformity, collection, approximation, lifting and multiplicity bounds. |
| [Finding](#finding) | [C44](../../claims/Yin_C_A0044_v1.md#decision-prescribed-finite-quotient) | Trivial quotient, conditioned matching law, switch, connectedness and torsion-freeness. |
| [Finding](#finding) | [C40](../../claims/Yin_C_A0040_v1.md#decision-matching-connectivity) | Vanishing fraction of first-side occurrences with nonunique labels. |
| [Finding](#finding) | [C46](../../claims/Yin_C_A0046_v1.md#decision-forced-letter-ratios) | Conditional incidence and extra-letter counts only. |
| [Finding](#finding) | [L54](../../ledger/Yin_L_A0054_v1.md#the-geometric-input-and-its-application-to-the-planted-laws) | Original-law marked girth from the reduced filling estimate. |
| [Finding](#finding) | [Ope26f](../../literature/pdf/Ope26f.pdf#page=4) | Section 2.1, alphabet, inverse pairs, exact types and first-side matching pools. |
| [Finding](#finding) | [MD26](../../literature/pdf/MD26.pdf#page=15) | Proposition 4.4 for the minimal free picture under the pattern-free hypotheses, at statement and application depth. |
| [Finding](#finding) | [C396](../../claims/Yin_C_A0396_v1.md#matrix-spaces-and-classes) | Comparison only. Equation (2) reduces to its positive map for isometries with adjoint left inverses. |
