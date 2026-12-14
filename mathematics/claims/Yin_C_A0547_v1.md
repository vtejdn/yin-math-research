---
author: Yin
---

# Haar measure on commuting projections without relative property (T)

The main agent for Yin developed this extension of [C544](Yin_C_A0544_v1.md#statement) on 14 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#route).
Instead of extracting a scalar action of a central generator, we apply a rapidly oscillating function to a Gaussian variable.
Its distribution approaches Haar measure even after conditioning on invariance under the one group element being tested.
This allows the group element to have an infinite conjugacy class and its spectral measure in the auxiliary representations to be singular.

## Statement

Let \(G\) be any discrete group and \(h\) an element of infinite order.
Use left convolution, the group von Neumann algebra \(M_G=\mathcal N(G)\) with trace \(\tau_G\), and \(\operatorname{tr}_G\) for the trace summed on matrix diagonals.
Use \(U_G\) for the affiliated operators, \(R_G\) for the actual \(*\)-regular closure of \(\mathbb C G\), and \(E_G\) for its [rank closure](Yin_C_A0417_v1.md#comparing-two-projection-lattices).
Group elements and scalar projections in matrix formulas act diagonally.
Suppose \((G,\langle h\rangle)\) **does not have relative property (T)**.
For every matrix projection \(P\) over \(E_G\) and every measurable subset \(S\) of the circle with normalized Haar measure \(|S|\),
\[
             \operatorname{tr}_G(P\wedge 1_S(h))
                           \le |S|\operatorname{tr}_G P .             \tag{1}
\]
If \(P\) commutes with \(h\), equality holds for all \(S\).
Equivalently in the commuting case,
\[
                     \operatorname{tr}_G(h^jP)=0
                                      \quad(0\ne j\in\mathbb Z).     \tag{2}
\]
Neither \(h\) nor \(P\) has to be central.
The proof of (1) for arcs works before imposing commutation and uses neither a determinant hypothesis nor finite approximations of the group.

More generally for any abelian \(A\le G\) define
\[
           A_0=\{a\in A:\exists\text{ finitely generated }L\le G,\ a\in L,\
                                   (L,\langle a\rangle)
                                \text{ has relative property (T)}\}.
\]
This is a subgroup containing the torsion of \(A\), closed under taking roots in \(A\).
Thus the original failure assumption on \(h\) gives \(A_0=\{1\}\) for \(A=\langle h\rangle\).
Conversely an exception to (2) forces the relative property already in a finitely generated subgroup containing \(h\).
With the [subgroup expectation](Yin_C_A0545_v1.md#statement) and \(e\in M_A\) any projection, one has
\[
         \operatorname{tr}_G(P\wedge e)
                  \le\|\mathbb E_{A_0}(e)\|\,\operatorname{tr}_G P .
                                                                        \tag{3}
\]
In particular every projection in \(E_G\cap U_A\) belongs to \(M_{A_0}\).

If \(A_0=\{1\}\), then
\[
       E_G\cap U_A\ \text{is a field},\qquad
                   \operatorname{tr}_A s(\mathbb E_A(P))\in\mathbb Z,  \tag{4}
\]
where the expectation acts entrywise and \(s\) is the support of a positive operator.
For \(r\ge1,\ a\in A,\ x\in E_G\cap U_A\), the equation \(x^r=a\) requires \(a\in A^r\).
These conclusions include \(A=\langle h\rangle\) under the original failure assumption, even when \(G\) has torsion.

For comparison, [C452](Yin_C_A0452_v1.md#statement) gives (2) for arbitrary infinite-order elements of sofic groups.
We do not prove the [full equality with the fraction field in C454](Yin_C_A0454_v1.md#statement) under the hypothesis here.

## Argument

### Asymptotically invariant functions on the circle

First suppose \(G\) countable.
By [the definition of relative property (T)](Yin_C_A0533_v1.md#statement) there are unitary representations \(\pi_n\) without nonzero \(h\)-fixed vectors and unit vectors \(\xi_n\) with
\[
                n\|\pi_n(g)\xi_n-\xi_n\|\longrightarrow0
                                           \quad(g\in G).            \tag{5}
\]
Indeed require displacement below \(n^{-2}\) on increasing finite sets exhausting \(G\).
Take the underlying real Hilbert spaces, using the real part of the inner product.
As in the [Gaussian construction of C544](Yin_C_A0544_v1.md#an-event-with-a-small-boundary), form probability spaces with measure-preserving \(G\)-actions carrying standard real Gaussian variables \(X_n\) such that the covariance of \(X_n\) and \(gX_n\) is \(\Re\langle \pi_n(g)\xi_n,\xi_n\rangle\).
One can take the law of the family indexed by \(G\) with that Gram kernel on the countable product, using independent standard real Gaussians for an orthonormal basis and translating the coordinate labels.
Define
\[
           W_n=\exp(i n X_n),\qquad
              \mathcal I_n=\text{the invariant sigma algebra of }h .
\]
Then \(\|gW_n-W_n\|_2\to0\) by (5) and the Lipschitz bound for the exponential.
The further property we need is
\[
                \left\|\mathbb E(W_n^b\mid\mathcal I_n)\right\|_2
                     \longrightarrow0 \qquad(0\ne b\in\mathbb Z).    \tag{6}
\]

Write \(\mu_n\) for the spectral probability of \(\pi_n(h)\) at \(\xi_n\).
It has no atom at \(1\), but \(\int |1-z|^2\,d\mu_n(z)\to0\) by (5).
For a positive integer \(j\), the Gaussian characteristic function and convexity give
\[
 \begin{split}
 \langle h^j W_n^b,W_n^b\rangle
   &= \exp\left(-b^2 n^2\int (1-\Re z^j)\,d\mu_n(z)\right)\\
   &\le \int \exp(-b^2n^2(1-\Re z^j))\,d\mu_n(z).
 \end{split}                                                         \tag{7}
\]
Average \(j=1,\ldots,M\) and let \(M\to\infty\) with \(n\) fixed.
The left side tends to the **square** of the norm in (6).
Indeed unitary averages converge strongly to the fixed projection, by telescoping on the range of the unitary minus the identity and then taking its closure.
On functions the fixed projection is conditional expectation onto \(\mathcal I_n\).

For each \(z\) the right integrand averages to the mean of \(v\mapsto\exp(-b^2 n^2(1-\Re v))\) on the closed group generated by \(z\), by geometric sums and uniform approximation by trigonometric polynomials.
The means are bounded by one, allowing integration.
To bound their integrals as \(n\to\infty\), take a short arc centered at one of normalized length \(\epsilon>0\).
Every group of order \(q\) puts at most \(\epsilon+2/q\) of its Haar probability there, including the circle with \(1/q=0\).
Outside the arc the exponential tends to zero uniformly.
For each fixed \(Q\), the mass under \(\mu_n\) of roots of unity of order at most \(Q\) tends to zero, by concentration near \(1\) and the absence of an atom there.
Thus the limit superior of the squared norms is at most \(\epsilon+2/Q\).
This proves (6).

Consequently for any fixed arc \(I\) of length \(\delta\) the events \(D_n=\{W_n\in I\}\) satisfy
\[
 \begin{split}
       \Pr(D_n\triangle gD_n)&\longrightarrow0 \qquad(g\in G),\\
       d_n=\mathbb E(1_{D_n}\mid\mathcal I_n)&\longrightarrow\delta
                                                  \quad\text{in } L^2.
 \end{split}                                                         \tag{8}
\]
For continuous functions of \(W_n\) the second assertion follows from (6) by uniform approximation.
It also gives ordinary weak convergence of their underlying spectral laws to Haar.
For the arc, approximate its indicator by a continuous function differing only near the endpoints, using contraction of conditional expectation and the small mass there.
For the first assertion use the same endpoint estimate with \(\|gW_n-W_n\|_2\to0\).
No assumption about mixing or even ergodicity of the auxiliary actions is needed.

### Commutators in rank

Use the finite tracial crossed product of the \(n\)-th action as in [C540](Yin_C_A0540_v1.md#crossing-an-event-boundary), and the same symbol \(D_n\) for the event projection and its diagonal copies.
The group von Neumann algebra embeds with its actual trace by the crossed-product Fourier formula.
Then for every finite matrix \(P\) over \(E_G\)
\[
                     \operatorname{rk}(D_nP-PD_n)\longrightarrow0.  \tag{9}
\]
For a letter \(g\) the rank equals the first probability in (8).
For any fixed regular expression use the rank estimates of C540 for sums, products, adjoints, matrix formation and relative inverses.
Here the estimate is on commutator **rank**, before the norm estimate there.
For a matrix with entries in the rank closure, approximation by a regular matrix with rank error at most \(\epsilon\) adds at most \(2\epsilon\) to the rank bound.
All ranks in the embedded group algebra are preserved by the normal trace-preserving inclusion, also for affiliated operators by their support projections.

### Vectors vanishing on a set of indices

Let \(S\) be an arc of length \(r<1\).
Choose \(\delta\in(r,1)\) in (8).
We claim in the scalar crossed product that
\[
                 \tau\big((1-D_n)\wedge 1_S(h)\big)
                                      \le \Pr(d_n\le r).            \tag{10}
\]
For fixed \(n\), work in the crossed product by \(\langle h\rangle\), since both projections and their meet belong there.
The trace is unchanged.
As \(h\) has infinite order, identify its trace Hilbert space with \(L^2(\Omega_n,\ell^2(\mathbb Z))\) by writing vectors as \(\sum_j h^j f_j\) with functions \(f_j\) on the probability space \(\Omega_n\).
Left \(h\) shifts the index and left \(D_n\) multiplies the \(j\)-th coordinate by \(1_{D_n}(h^j x)\) for the point action, with the opposite direction giving the same argument.
The vector of the meet vanishes at those indices where this indicator is one.
Its index Fourier transform is supported in \(S\).

The weighted averages
\[
           \frac1{2R}\sum_{1\le |j|<R}
                       \log(R/|j|)\,1_{D_n}(h^j x)
                                   \ \longrightarrow\ d_n(x)
\]
converge in \(L^2\) as integer \(R\to\infty\).
Indeed the weight sum tends to one, and summation by parts on each bounded coboundary gives an error \(O((1+\log R)/R)\) by telescoping.
Bounded functions are dense in \(L^2\) and the differences with their translates span a dense subspace of the orthogonal complement of the fixed vectors.
This proves the claim of convergence.
Take a subsequence giving pointwise convergence almost everywhere including all integer translates.

At each such \(x\) where the sequence \(f_j(x)\) for the meet is nonzero, modulate by a scalar phase in the index to center the band \(S\).
The entire-function estimate of [C544, (6)–(7)](Yin_C_A0544_v1.md#a-rotation-and-two-spectral-projections) then gives \(d_n(x)\le r\).
In detail the sequence is sampled from an entire function of exponential bound \(C_x\exp(\pi r|\Im v|)\).
Centering at a nonzero sample, Jensen's formula bounds the logarithmically weighted zero count by \(2rR+O_x(1)\).
The prescribed zeros contribute at least \(2R(d_n(x)+o(1))\) along the chosen subsequence, since the limit is invariant.
Thus the meet is supported on the invariant event \(d_n\le r\), proving (10).
The right side tends to zero by (8).

### The spectral cut

Let \(P\) be a projection of size \(k\) over \(E_G\) and \(Q=P\wedge 1_S(h)\).
Use the same unnormalized matrix trace in each crossed product.
By (10),
\[
 \operatorname{tr}_G Q
     \le \operatorname{rk}(D_n Q)+ k\Pr(d_n\le r)
     \le \operatorname{rk}(D_n P)+o(1).
\]
Here the lost dimension in the first step is the meet of \(Q\) with \(1-D_n\).
Further,
\[
 \begin{split}
 \operatorname{rk}(D_nP)
  &\le \operatorname{tr}(D_nP)+\operatorname{rk}(D_nP-PD_n)\\
  &= \Pr(D_n)\operatorname{tr}_G P+o(1).                             \tag{11}
 \end{split}
\]
Indeed \(PD_nP\) has support of trace \(\operatorname{rk}(D_nP)\), and is the identity on the common range.
The dimension in that support outside the common range is the rank of \((1-P)D_nP\), since the kernel of this last map in \(P\) is the orthogonal sum of \(P\wedge D_n\) and \(P\wedge(1-D_n)\).
This gives the inequality.
The equality uses the tracial crossed-product formula and (9).
Let \(n\) tend to infinity and then \(\delta\) decrease to \(r\).
This gives (1) on arcs, including the trivial full-circle case by inclusion.

If \(P\) commutes with \(h\), the meets for an arc and its complement add to \(P\).
The inequalities add to equality, since endpoints have zero group trace.
Thus the trace spectral measure is \(\operatorname{tr}_G P\) times Haar by its values on arcs.
This proves (2) and equality in (1) for every measurable \(S\) in this case.
The argument used the absence of the relative property only for \(h\), with no separate assumption on its powers.

In fact arcs satisfy (1) provided there is no finitely generated subgroup \(L\le G\) containing \(h\) with the relative property for \(\langle h\rangle\).
This suffices even for uncountable groups.
Approximate \(P\) in rank by projections over \(R_G\) as in [C417](Yin_C_A0417_v1.md#operations-and-limits).
Each is over the regular closure for the finitely generated subgroup generated by its labels and \(h\), so the arc inequality applies to that approximant by [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Both sides pass to the limit.
The trace of a meet with a fixed projection changes by at most the rank of the difference, by intersecting with its kernel.
In particular the approximating projections need not commute with \(h\).
This proves the stronger assertion for arcs and the resulting Haar assertion in the commuting case.

### Arbitrary abelian cuts

We check the subgroup assertion.
Each finite-order element belongs to \(A_0\) by averaging over its cyclic group.
For \(a,b\in A_0\) take the finitely generated subgroup generated by their two witnesses.
There are finite tests in this subgroup forcing a unit vector to be within \(1/4\) of each of the two fixed spaces, by [C540](Yin_C_A0540_v1.md#relative-property-and-projective-comparison).
The two projections commute since \(a,b\) commute, so their product does not annihilate the vector.
This proves closure under products and inverses follow from the same fixed space.
If \(a^d\in A_0\) with \(d>0\), adjoin \(a\) to its witnessing subgroup and require in addition that the vector have displacement under \(a\) less than \(1/(4d)\).
Project first onto the \(a^d\)-fixed space, losing less than \(1/4\) in norm, and then average its first \(d\) translates by \(a\).
The projected displacement did not increase because the first projection commutes with \(a\).
Thus the average is nonzero and \(a\)-fixed.
This proves root closure.
If the original pair fails the relative property, so do all subgroups containing \(h\) by restriction of tests.
The assertion about \(\langle h\rangle\) now follows.

For (3) put \(s_0=\|\mathbb E_{A_0}(e)\|\).
If \(s_0=1\) the assertion is immediate, and \(s_0=0\) forces \(e=0\).
For \(0<s_0<1\) take the [largest maximizing projection of C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) over \(E_G\) in the size of \(P\) for the objective
\[
                     \operatorname{tr}_G(V\wedge e)
                                    -s_0\operatorname{tr}_G V .
\]
As in [C545](Yin_C_A0545_v1.md#measurable-cuts), conjugation by each member of \(A\) preserves the objective and projection lattice.
Thus this largest maximizer \(V\) commutes with \(A\).
By (2) applied separately at each \(a\in A\setminus A_0\), the nonnegative sum \(v\) of the diagonal entries of \(\mathbb E_A(V)\) belongs to \(M_{A_0}\).
This uses exactly the vanishing of the Fourier coefficients off \(A_0\).
Since \(V\) commutes with \(e\),
\[
       \operatorname{tr}_G(V\wedge e)=\tau_A(e v)
           =\tau_A(\mathbb E_{A_0}(e)v)
           \le s_0\operatorname{tr}_G V .
\]
The maximum is zero since the zero projection is a competitor.
This proves (3) and, by the cyclic case, (1) for all measurable subsets.
A projection in \(E_G\cap U_A\) is bounded and commutes with \(A\), so its own Fourier support lies in \(A_0\) by the same reasoning.

### Fields, supports and roots

Suppose \(A_0=\{1\}\).
The intersection \(E_G\cap U_A\) is a field by the absence of nontrivial projections in the intersection and closure under relative inverses.
For clarity we check the hypotheses in the two enlargements used in the [support and root argument of C545](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup).

First take the countable amalgam of copies \(\Omega=*_{A,i\ge1}G_i\).
The folding homomorphism to \(G\) is the identity on \(A\).
An element of \(A\) with a witness in \(\Omega\) would have a witness given by the image of that subgroup in \(G\), since a relative test passes to the quotient by pulling back unitary representations.
Hence the intersection for \(A\le\Omega\) is also a field.
The join of the copies of \(P\) lies over \(E_\Omega\) by rank closure.
It is supported in \(M_A\) entrywise by permutation invariance of the copies and the infinite orbit of every reduced word outside \(A\).
It equals \(s(\mathbb E_A(P))\) by minimality as a projection over \(M_A\) dominating \(P\).
Indeed an upper bound over \(M_A\) for \(P\) dominates every copy, and dominates \(P\) exactly when it dominates this support by faithfulness of the expectation.
Its matrix trace over the commutative field is an integer by diagonalization of an idempotent.
This proves (4).

Next \(A\) is torsion-free, so we can enlarge it in its rationalization by a formal \(r\)-th root \(v\) of \(a\), obtaining \(A'\).
Consider \(G'=G*_A A'\).
For any nonidentity \(b\in A\), no finitely generated subgroup of \(G'\) can witness the relative property for \(b\).
Include a finite generating set of the proposed witness subgroup in its test, which preserves the same tolerance.
The enlarged test involves only finitely many \(G\)-letters and \(A'\)-letters by reduced words.
To handle arbitrary cardinalities take the subgroup \(G_1\) generated by the \(G\)-letters, the elements of \(A\) occurring in the \(A'\)-letters written using \(v\), \(b\), and \(a_1=v^{d}\in A\), where \(d\) is the order of the class of \(v\) modulo \(A\).
With \(A_1=G_1\cap A\), put \(A'_1=\langle A_1,v\rangle\).
Then \(G_1*_{A_1}A'_1\) embeds in \(G'\) by normal form, since \(A'_1\cap A=A_1\).
It contains the putative test and \(b\).

There are representations of \(G_1\) without \(b\)-fixed vectors with unit vectors almost invariant on any desired finite set, since \(G_1\) is finitely generated and \(b\notin A_0\).
Extend these to the smaller amalgam by the principal Borel \(d\)-th root of the unitary for \(a_1\) as the unitary for \(v\).
It commutes with \(A_1\), and \(v^d=a_1\) is the only further relation needed by the definition of \(d\).
The extended vectors remain almost invariant on the test by including \(a_1\) and all the original letters involved.
Indeed the displacement under this root is bounded by the displacement under the original unitary by the scalar inequality for arguments in \([-\pi,\pi]\).
This contradicts the assumed test, since a test in a subgroup also works in any containing group.
Every nonidentity element of \(A'\) has a nonidentity power in \(A\), so the subgroup property already proved excludes all nonidentity elements from the corresponding \(A'_0\).
Thus \(E_{G'}\cap U_{A'}\) is a field as well.
If \(x^r=a\), then \(x/v\) is a scalar root of unity by factorization over \(\mathbb C\).
Hence \(v\) belongs to \(U_A\), forcing \(v\in A\) by its group support.
This proves the last assertion.

### Scope and comparison

The search of 14 December 2026 UTC covered relative property (T), asymptotically invariant sets, Gaussian actions and spectral measures of cyclic subgroups.
I checked the Gaussian construction with a half-space event in [BHV08, draft of 23 February 2007, Section 6.3, pp. 283–284](../literature/pdf/BHV08--draft-2007.pdf#page=289).
Here the real Gaussian variables were built directly on the coordinate space.
We use almost invariance of a sequence of actions and do not assume that a single weakly mixing action is available.
The estimate (7) for oscillating functions supplies the separate conditioning needed for (10).
The proof uses the elementary entire-function calculation from C544 without its assumption of centrality.
The subgroup and field conclusions do not decide whether relative property (T) can actually support an exception to (2).

## Current assessment

[Selected decision](#decision-reviewed-cyclic-gaussian)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T02:32 |
| status | open |
| reason | The conditional Gaussian estimate, spectral cut, passage to regular expressions and the two group enlargements await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All assertions (1)–(4) including arbitrary cardinalities, the local test, supports and roots. |
| argument | [Argument](#argument) | Whole proof including (5)–(11) and both enlargements. |
| dependency | [C540](Yin_C_A0540_v1.md#crossing-an-event-boundary) | Rank estimates for regular expressions and the tracial crossed product, with the [relative closeness argument](Yin_C_A0540_v1.md#relative-property-and-projective-comparison). |
| dependency | [C544](Yin_C_A0544_v1.md#a-rotation-and-two-spectral-projections) | The centered entire-function estimate (7), with the weighted convergence proved here for general actions. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Projection approximation, meets, complete projection lattice and [largest maximizer](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice). |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, rank, support projections and actual inverses. |
| dependency | [C545](Yin_C_A0545_v1.md#measurable-cuts) | Maximization for abelian cuts and [support and root arguments](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup), with the hypotheses here checked separately. |
| dependency | [Normal form](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Group embeddings and reduced words over the specified common subgroup. |
| support | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=289) | Draft pp. 283–284 on the Gaussian realization in Section 6.3. |
| support | [C452](Yin_C_A0452_v1.md#statement) | Separate conclusion for sofic groups. |

### Decision reviewed-cyclic-gaussian

| Field | Value |
| --- | --- |
| date | 2026-12-14T02:44 |
| status | proved |
| reason | Oscillating functions of the Gaussian vectors become uniform conditionally on the cyclic invariant sets. The arc estimate follows by counting the zero samples before passing to the abelian maximizer. The finite witness test can include a generating set in the root enlargement. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All assertions (1)–(4) including arbitrary cardinalities, the local test, supports and roots. |
| argument | [Argument](#argument) | Whole proof including (5)–(11) and both enlargements. |
| dependency | [C540](Yin_C_A0540_v1.md#crossing-an-event-boundary) | Rank estimates for regular expressions and the tracial crossed product, with the [relative closeness argument](Yin_C_A0540_v1.md#relative-property-and-projective-comparison). |
| dependency | [C544](Yin_C_A0544_v1.md#a-rotation-and-two-spectral-projections) | The centered entire-function estimate (7), with the weighted convergence proved here for general actions. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Projection approximation, meets, complete projection lattice and [largest maximizer](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice). |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, rank, support projections and actual inverses. |
| dependency | [C545](Yin_C_A0545_v1.md#measurable-cuts) | Maximization for abelian cuts and [support and root arguments](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup), with the hypotheses here checked separately. |
| dependency | [Normal form](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Group embeddings and reduced words over the specified common subgroup. |
| support | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=289) | Draft pp. 283–284 on the Gaussian realization in Section 6.3. |
| support | [C452](Yin_C_A0452_v1.md#statement) | Separate conclusion for sofic groups. |
| review | [Independent finding R490](../audits/reviews/Yin_R_A0490_v1.md#finding) | Whole proof including arbitrary cardinalities, both cut estimates, local relative property, supports and adjoining roots. |
