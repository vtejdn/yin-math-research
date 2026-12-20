---
author: Yin
---

# Continuity of the factorial measure and the commutator spectrum

For [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) the operation of resolving the trace into factors raises a question even before rank is considered.
Which small spectral values control the stability of this resolution?

## Statement

### A criterion for any convergent sequence

Use the compact space \(K\) of laws of \(d\) self-adjoint contractions and the factorial measure \(\mu_\lambda\) of [C849](Yin_C_A0849_v1.md#factorial-resolution-of-a-marked-law).
In the tracial Hilbert space of the generated algebra \(N_\lambda\) put
\[
          D_\lambda=\sum_{i=1}^d (L_{X_i}-R_{X_i})^2,\qquad
          \gamma_{\lambda,w}(J)
             =\|1_J(D_\lambda)w(X)\|_2^2
\]
for each word \(w\), with left and right multiplication on the **same** \(L^2(N_\lambda)\).
These are vector spectral measures, distinct from the independent tensor trace in [C849, (4)](Yin_C_A0849_v1.md#a-diagonal-test-of-fiber-size).

Suppose \(\lambda_n\to\lambda\) in moments.
The following are equivalent.

1. \(\mu_{\lambda_n}\to\mu_\lambda\) weakly as probabilities on \(K\).
2. For every word \(w\), \(\gamma_{\lambda_n,w}(\{0\})\to\gamma_{\lambda,w}(\{0\})\).
3. For every word \(w\),
   \[
             \lim_{\delta\downarrow0}\sup_n
                        \gamma_{\lambda_n,w}((0,\delta])=0.            \tag{1}
   \]

More precisely, if a subsequence of the factorial measures converges weakly to \(\rho\), then the barycenter of \(\rho\) is \(\lambda\), and along that subsequence
\[
 \gamma_{\lambda,w}(\{0\})-\lim_n\gamma_{\lambda_n,w}(\{0\})
       =\int_K\int_K|\zeta(w)-\eta(w)|^2\,d\mu_\eta(\zeta)\,d\rho(\eta).
                                                                         \tag{2}
\]
Thus every lost atom in this formula is the variance caused by resolving the limit laws once more.

### All possible limits

Fix a family of polynomial relations and write \(K_0\subseteq K\) for the corresponding closed set of tracial laws.
Write \(F\) for the closure in \(K_0\) of its factorial laws.
At each \(\lambda\in K_0\) the possible weak limits of \(\mu_{\lambda_n}\) along sequences in \(K_0\) with \(\lambda_n\to\lambda\) are exactly all probabilities on \(F\) of barycenter \(\lambda\).
In particular resolution is continuous on \(K_0\) at \(\lambda\) exactly when \(\mu_\lambda\) is the only such probability.

On the unrestricted space with \(d\ge2\), \(F=K\).
Resolution is continuous exactly at factorial laws, even if convergence of the input is strengthened to operator norm convergence in a common finite tracial extension.
For one self-adjoint coordinate it is continuous everywhere in moments.
With \(d\ge2\), at a law having two coordinates of diffuse scalar distributions, the same continuity criterion holds even when the marginal laws on two disjoint blocks partitioning the coordinates, one such coordinate in each, are both fixed exactly.

## Argument

### Atoms in the tracial Hilbert space

The norm of \(D_\lambda\) is at most \(4d\) and its moments against \(w(X)\) are fixed finite combinations of word moments.
The reason is that left and right multiplication commute and \(X_i\) is self-adjoint.
Thus \(\gamma_{\lambda_n,w}\to\gamma_{\lambda,w}\) weakly on a common compact interval.
The zero projection is projection onto the intersection of the commutator kernels.
By [C848](Yin_C_A0848_v1.md#finite-scale-and-iteration) its value at a word is the center-valued trace.
Therefore [C849, (1)](Yin_C_A0849_v1.md#factorial-resolution-of-a-marked-law) gives
\[
        \gamma_{\lambda,w}(\{0\})
                 =\int_K|\eta(w)|^2\,d\mu_\lambda(\eta).              \tag{3}
\]
The right side explains why one word at a time suffices.

Weak convergence to \(\rho\) along a subsequence gives its barycenter by testing each word.
By the uniqueness and Borel assertions of C849,
\[
                     \mu_\lambda=\int_K\mu_\eta\,d\rho(\eta).
\]
Indeed the mixture is concentrated on factorial laws and integrates the word coordinates correctly.
Combining with (3), the difference in (2) is the integral of the conditional variance in that formula.
If all these differences vanish, then for \(\rho\)-almost every \(\eta\) the probability \(\mu_\eta\) is its point mass, since the countable coordinates separate laws.
This forces \(\eta\) factorial there and hence \(\rho=\mu_\lambda\).
Compact metrizability of the probability space now proves that assertion 2 implies assertion 1, and (3) gives the converse.

For a finite measure sequence converging weakly on \([0,4d]\), convergence of the zero masses implies weak convergence after subtracting the zero atoms.
The resulting limit has no mass at zero.
Continuous cutoffs equal to one on small initial intervals give (1) on the tail of the sequence, and the finitely many earlier measures have the same vanishing positive tails individually.
Conversely a continuous cutoff between zero and one, equal to one at zero and supported in \([0,\delta]\), differs in integral from the zero mass by at most the quantity bounded in (1).
First use weak convergence, then let \(\delta\) decrease, obtaining assertion 2.
No logarithmic tightness is needed.

### Possible limits on presentations

Each relation \(p=0\) cuts out the closed face \(\lambda(p^*p)=0\), by the faithfulness of the tracial representation and positivity.
The intersection \(K_0\) is a closed face.
For an input there the support of its resolution lies in \(K_0\) by [C849](Yin_C_A0849_v1.md#transport-of-the-data), hence in \(F\) by concentration on factorial laws.
Closedness and the barycenter test prove necessity.
Conversely approximate any probability on \(F\) by finitely supported probabilities on the factorial laws of \(K_0\).
One can partition the compact metric set into finitely many Borel sets of small diameter and place their masses at nearby factorial points.
Their barycenters lie in \(K_0\), converge to the desired law and have exactly those measures for their resolutions.
This proves sufficiency.
At a factorial law the only representing measure even on the whole space is its point mass.
Indeed conditioning any other measure on a nonconstant real or imaginary word coordinate would contradict extremality.
For one generator the factorial laws are scalar evaluations and already closed.

### Approximation in a common operator norm

For comparison, [Ioana, Spaas and Vigdorovich, Theorem A](../literature/pdf/ISV25--arxiv-v2.pdf#page=2) treats density of extreme traces for full free products.
Their [Corollary 4.4](../literature/pdf/ISV25--arxiv-v2.pdf#page=16) uses a free unitary path when one of the two algebras is diffuse.
We give the two-diffuse-coordinate argument directly to specify the fixed marginals and the norm control.

Let \(A\) be a finite tracial von Neumann algebra, \(C\) a diffuse abelian one, and take their reduced scalar free product \(M\), as in [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data).
For a diffuse self-adjoint \(S\in A\), every element of \(M\) commuting with \(S\) belongs to \(A\).
Here diffuse means the scalar spectral measure has no atoms.
Indeed the cumulative distribution function of \(S\) gives a uniform variable on \([0,1]\) by scalar integration, and exponentiating it with factor \(2\pi i\) gives a Haar unitary \(v\in W^*(S)\).
Its positive powers converge weakly to zero in \(L^2(A)\) by orthonormality.
The orthogonal complement of \(L^2(A)\) in \(L^2(M)\) is spanned densely by reduced words containing a centered \(C\) letter.
It has the \(A\)-bimodule Hilbert space decomposition
\[
           L^2(A)\otimes \mathcal K\otimes L^2(A)
\]
where \(\mathcal K\) is the sum of the alternating centered tensor spaces beginning and ending in \(C\).
The unit vectors at either endpoint allow the corresponding outer \(A\) letter to be absent.
The decomposition follows by grouping the reduced words of the scalar free product, with left and right actions on the two outside factors.
Conjugation by \(v^n\) on this space converges weakly to zero.
For elementary tensors with bounded outside vectors the first factor of the pairing tends to zero by the weak convergence of \(v^n\), and the other factors are bounded.
Density and the unitary bound finish the proof.
An element commuting with \(S\) has invariant complementary projection, which consequently vanishes.

Choose a nonscalar \(u\in C\) unitary, arbitrarily close to the identity in operator norm, for instance \(u=\exp(it h)\) for \(h\) uniform on \([0,1]\) and \(0<t<1\).
Then \(A\cap uAu^*=\mathbb C\).
For \(a\in A\) centered, free reduction gives
\[
                       E_A(uau^*)=|\tau(u)|^2 a .
\]
This follows by splitting \(u\) into its trace and centered part.
All terms containing a centered \(C\) letter have zero expectation because \(a\) is centered.
If \(uau^*\) belongs to \(A\), equality of the two \(L^2\) norms forces \(a=0\) since \(|\tau(u)|<1\).

Take now two blocks generating subalgebras of \(A\), each containing a diffuse self-adjoint element from its own coordinates.
Leave the first block unchanged and conjugate the second by \(u\).
Every element commuting with the new tuple in \(M\) belongs to \(A\cap uAu^*\) by applying the diffuse argument in the two positions.
The generated algebra is a factor and the two block laws are unchanged.
All changes tend to zero in operator norm in this single ambient algebra.
The same reasoning works if the diffuse self-adjoint element in a block is available only in the von Neumann algebra of the block.

For a general tuple with \(d\ge2\) first enlarge its algebra to \(A=N_\lambda\bar\otimes L^\infty([0,1])\) with product trace and let \(h_0\) be the independent central coordinate uniform on \([-1,1]\).
Replace each of the first two coordinates by
\[
                     (1-t)X_j+t h_0 ,\qquad 0<t<1.
\]
These are self-adjoint contractions with diffuse distributions since the marginal is an ordinary convolution with a diffuse probability.
They are within \(2t\) of the original coordinates.
Apply the preceding conjugation to the second of them in the same \(M=A*C\), leaving all the other coordinates in the first block.
This gives factorial approximants in norm.
Consequently \(F=K\).
At any nonfactorial law the resulting point masses converge to the point mass of that law, which differs from its factorial measure.
In the two diffuse blocks the first perturbation by \(h_0\) is unnecessary.
Necessity of factoriality follows in each of the claimed topologies, and sufficiency follows from moment continuity at factorial laws.

## Current assessment

[Selected decision](#decision-reviewed-central-continuity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T03:10 |
| status | open |
| reason | Check the commutator mass criterion for arbitrary convergent sequences and all continuity and approximation statements. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Variance identity, possible limiting resolutions on closed presentations, and precise continuity loci, including fixed marginals in the diffuse case. |
| argument | [Argument](#argument) | Moments of the standard bimodule, barycentric uniqueness, finite approximants and norm perturbation in the scalar free product. |
| dependency | [C849](Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Center-valued coordinates, extreme laws, uniqueness, Borel dependence and support of the resolution. |
| dependency | [C848](Yin_C_A0848_v1.md#decision-reviewed-localization) | Kernel of the commutators as the range of projection onto the center in the tracial Hilbert space. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Scalar free product and the orthogonal reduced-word spaces. |
| support | [ISV25](../audits/literature/ISV25/readme.md#unaudited-discovery-overview) | Theorem A and Corollary 4.4 for comparison with the free unitary perturbation. |

### Decision reviewed-central-continuity

| Field | Value |
| --- | --- |
| date | 2026-12-20T03:13 |
| status | proved |
| reason | The variance identity accounts exactly for the loss in the tracial commutator atom. It yields the continuity criterion and agrees with the classification of all limits in the given moment topology. The norm and fixed-marginal conclusions have separate witnesses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Variance identity, possible limiting resolutions on closed presentations, and precise continuity loci, including fixed marginals in the diffuse case. |
| argument | [Argument](#argument) | Moments of the standard bimodule, barycentric uniqueness, finite approximants and norm perturbation in the scalar free product. |
| dependency | [C849](Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Center-valued coordinates, extreme laws, uniqueness, Borel dependence and support of the resolution. |
| dependency | [C848](Yin_C_A0848_v1.md#decision-reviewed-localization) | Kernel of the commutators as the range of projection onto the center in the tracial Hilbert space. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Scalar free product and the orthogonal reduced-word spaces. |
| support | [ISV25](../audits/literature/ISV25/readme.md#unaudited-discovery-overview) | Theorem A and Corollary 4.4 for comparison with the free unitary perturbation. |
| review | [R805](../audits/reviews/Yin_R_A0805_v1.md#finding) | Independent inspection of the three equivalent conditions, all limit probabilities, the free perturbation, and each use of the input laws. |
