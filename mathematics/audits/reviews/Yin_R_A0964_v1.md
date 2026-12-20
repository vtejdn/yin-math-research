---
author: Yin
---

# Exact relative independence and maximum support trace in C1006

## Finding

At 2026-12-20T18:41 UTC I independently reviewed the full statement and argument of [C1006 v1 registered at 2026-12-20T18:37 UTC](../../claims/Yin_C_A1006_v1.md#decision-initial).
I was the isolated initial reviewer for Yin and took no part in proof development.
I received the fixed claim, its mathematical inputs, the applicable rules and access to the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I read the claim first and checked its dependencies and the indicated original passages.
After forming my findings I consulted [R962](Yin_R_A0962_v1.md#finding) and [R963](Yin_R_A0963_v1.md#finding) for the unchanged underlying proofs of C1004 and C1005 at the uses below.
I received no prior finding on C1006, development discussion or author defense.

The proof establishes the equivalence on each prescribed nonzero support, simultaneous testing for the stated countable family and the maximum trace in (2), including the exact additional pairings.
It recovers the conclusion of Pop14 Theorem 4.3 in both classes.
I found no missing mathematical step or unresolved source input for these conclusions.
This review makes no assessment of Task completion.

### The diagonal tests

I checked [Kirchberg and Rørdam, arXiv:1209.5311v5, Lemma 3.1 and its proof, pp. 8–9](../../literature/pdf/KR14b--arxiv-v5-kirchberg-rordam.pdf#page=8).
The coordinate sets can be the closed operator norm balls of radius two because the witnesses for finite lists are contractions in the quotient.
Each parameter needs one bounded representative, and the bound can depend on that parameter.
The ultralimit computes each fixed error, including the continuous functional calculus for the contraction constraint and the trace norm.
For fixed \(k\), witnesses with the first \(k\) ultralimits strictly below \(1/k\) meet all those bounds at once on a set in \(\omega\).
Intersecting with \(n\ge k\) gives \(j(n)\ge k\) there.
Thus the chosen indices tend to infinity along \(\omega\), and the unconstrained choices at \(j(n)=0\) have no effect.

The coordinate expectations descend by \(L^2\) contraction and have the defining [trace pairing](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data).
In [the averaging argument of C976](../../claims/Yin_C_A0976_v1.md#variation-in-the-original-factor), the minimum norm point is bounded by the weak-star compactness of the operator norm ball and uniqueness of the trace pairings.
For conjugation by \(\mathcal U(Q_n)\) it lies in \(Q_n'\cap M_n\) and preserves the pairings against that entire commutant.
The distance from \(x_n\) to it is bounded by the supremum of the commutator norms.
A choice within \(1/n\) of each supremum is a unitary sequence in the product, so commutation with the product forces these distances to tend to zero along \(\omega\).
This gives exactly the product description of \(D\) in case 1.

In case 2, commutation with the dense list suffices since \(\|[z,d]\|_2\le2\|z\|\|d\|_2\).
For a separable target, the trace tests on its dense list detect its whole expectation by \(L^2\) continuity.
For a product target the single coordinate expectation test detects zero even without separability.
All targets use the unital, trace-preserving convention of the cited embedding criterion.
A finite collection of these requirements involves only finitely many targets, and a countable union of the tests remains countable.

### Nonembedding for the second class

Here \(p\) ranges over nonzero projections.
In a diffuse corner, normality of the trace allows increasing joins in the maximality argument for a half, and any positive deficit admits a small nonzero piece of the remainder.
At each depth the signs on the new pairs sum to trace zero on each parent, giving orthogonality to every earlier sign.
Each has squared \(L^2\) norm \(\tau(p)\) in the ambient trace.
A ball of radius \(\sqrt{\tau(p)}/2\) therefore contains at most one sign.
Avoiding finitely many such balls is possible within the contraction ball, and the distance lower bounds are expressed by the positive parts of the deficits.
The diagonal test with \(z=pzp\) and the contraction constraint excludes a countable dense list.

This applies first to \(pMp\) by the type assumption.
The [corner identity in C1004 (3)](../../claims/Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence) uses only the central support construction and the block lift before any use of nonembedding.
In particular its application here is acyclic.
For minimal \(p\) in \(Q\), it would identify \(pMp\) with the separable image \(Dp\) of \(D\) under multiplication by \(p\).
Thus every \(pQp\) is diffuse, and adding the commutator tests gives nonseparability of its unit ball.

For a proposed intertwiner the support condition makes \(d=E_{pQp}^{pMp}(vv^*)\) faithful on \(p\), since \(\tau(x^*xd)=\|xv\|_2^2\) and \(xv=0\) implies \(xvv^*=0\).
For a difference \(x\) of two contractions and \(s=1_{[\delta,\infty)}(d)\), the estimate in the proof is
\[
 \|x\|_2^2\le \delta^{-1}\tau(x^*xd)+4\tau(p-s)
          \le \delta^{-1}\|\psi(x)\|_2^2+4\tau(p-s).
\]
Here \(d\ge\delta s\) and \(xv=v\psi(x)\).
Taking \(\delta\) small first proves continuity of the inverse on the image of the ball.
That image is a subspace of a separable metric space, contradicting nonseparability of the ball.
This verifies the required nonembedding without any trace-preservation assumption on \(\psi\).

### The fixed support

For \(y\in D\), commutation with \(u\) and traciality give
\(\tau(yu^*xu)=\tau(yex)=\tau(yexe)\).
The test with \(P=D\), two centered letters \(u^*,u\) and identity endpoints therefore proves necessity.

Conversely, [C1004](../../claims/Yin_C_A1004_v1.md#decision-reviewed-prescribed-support) now applies to each finite collection of targets together with \(D\).
Each of the \(m=2^j\) equivalent pieces of \(e\) has expectation \(E_D(e)/m\) by pairing with \(D\) and cycling the connecting partial isometries.
For \(0<|k|\le N<m\) the sum of the \(k\)-th powers of the roots of unity vanishes, giving \(E_D(u_0^k)=0\).
These coefficients are supported on \(e\), and the original interior letters satisfy the required compressed centering.
The expansion \(u^k=v u_0^k v^*\) works for both signs since \(v^*v=vv^*=e\).
A word of length \(l\) has \(2l\) occurrences of \(v,v^*\), with the original endpoints unchanged, also when \(l=1\).
Thus the finite list is controlled by one application of C1004 with twice the largest length.
For each contraction \(y\in P\), \(|\tau(y^*W)|\le\|E_P(W)\|_1\).
The selected \(u\) already has both supports equal to \(e\) and all required finite power traces zero.

After diagonal selection the normalized trace divides the power traces by \(\tau(e)>0\).
Their vanishing and density of trigonometric polynomials determine Haar measure and hence a diffuse abelian algebra.
The nonconstant powers span a dense subspace of its centered \(L^2\) space.
With the other entries fixed, each slot is continuous in \(L^2\) with bound the product of the other operator norms.
This justifies both density extensions separately in each slot even for sets without uniform norm bounds.
An empty \(X\) leaves precisely the one-letter tests.

### Support and spectral value

For a feasible \(h\) use [C1005 (1)–(2)](../../claims/Yin_C_A1005_v1.md#attainable-supports) with target \(D\) alone.
In (2) the endpoints \(I,x\) give the required small \(L^1\) norms by feasibility.
The endpoints \(I,T_j\) and \(I,I\) yield the pairings and trace to arbitrary accuracy since \(E_D\) preserves the trace.
The approximants are projections under \(f\), so the membership, projection and support equations can be imposed simultaneously.
The diagonal test gives one projection, and \(L^2\) continuity restores all of \(X\).
The fixed-support argument then handles every further target with that same projection.
The zero trace case gives \(h=e=0\) by faithfulness and includes \(f=0\).

Conversely each support is feasible, including zero.
The feasible set cut out of the corner interval by the normal trace pairings is weak-star compact and the objective is continuous.
In [C1005 (3)](../../claims/Yin_C_A1005_v1.md#a-dual-spectral-formula), \(T=f\) gives \(\tau(hT)=\tau(h)\).
The multipliers test \(\operatorname{Re}\tau(E_D(hx)d)\) and replacing \(d\) by \(id\) detects the other part.
The finite separation argument permits the empty list and gives the infimum of positive-part traces with the original trace.
Consequently a maximizing effect supplies an actual support of maximum trace.
No attainment of the dual infimum or largest projection in the projection order is required.

### Source correspondence

I checked the second text of Pop14, arXiv:1308.3982v3, including [§1.1](../../literature/pdf/Pop14--arxiv.pdf#page=35), [§§1.4–1.6](../../literature/pdf/Pop14--arxiv.pdf#page=38), [§4.1 and Proposition 4.2](../../literature/pdf/Pop14--arxiv.pdf#page=51) and [Theorem 4.3, printed p. 21, PDF p. 52](../../literature/pdf/Pop14--arxiv.pdf#page=52).
The two classes match after imposing the finite factor and dimension hypotheses.
In the product class the required nonembedding is in the ultraproduct itself.
In the second class the calculation above supplies the needed part of Proposition 4.2(5).
For a separable subspace \(X\subset M\ominus D\), \(e=f=I\) is feasible.
Taking \(a=x_0,\ c=x_n,\ l=n\) in (1), with endpoints in \(X\cup\{I\}\), gives exactly the words of Theorem 4.3 with \(B\) as its abelian algebra.
The [arbitrary-corner obstruction](../literature/Pop14/Yin_U001.md#an-arbitrary-corner) concerns a different hypothesis.
For the example there, any nonzero \(e\le f\) has \(\tau(e(f-I/2))=\tau(e)/2\), so it fails the required compressed test.
Neither Lemma 3.2 nor Lemma 4.5 enters this proof.

I accept the tracial quotient and factor assertion of [AP18, §5.4, Proposition 5.4.1](../../literature/pdf/AP18.pdf#page=81) at their stated scope in the undated draft, also recorded in Pop14 §1.6.
The draft gives the proof for a constant sequence.
In the adjacent [Lemma 5.4.2(i), printed p. 76](../../literature/pdf/AP18.pdf#page=82), the spectral interval in the proof omits the endpoint \(1\), which would lose the identity for a constant identity representative.
The cited Lemma 5.4.3 on the same page includes that endpoint.
C1006 uses bounded representatives and tests in the quotient and requires no coordinate projection lifts of prescribed trace.
I used the accepted local quantization and nonembedding statements of Pop14 through C1004, without re-auditing their cited originals, the general ultraproduct theory or the journal edition of Pop14.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1006 v1 statement](../../claims/Yin_C_A1006_v1.md#statement) | Both classes, prescribed supports, all allowed targets and coefficients, countable pairings, maximum support trace and the full-support specialization. |
| [Finding](#finding) | [C1006 v1 argument](../../claims/Yin_C_A1006_v1.md#argument) | Whole proof, including the commutant, nonseparable corners, nonembedding, diagonal tests, conjugated powers, density extensions and spectral optimization. |
| [Finding](#finding) | [C1004 v1](../../claims/Yin_C_A1004_v1.md#decision-reviewed-prescribed-support) | Unconditional corner identity, equivalent partitions and simultaneous finite tests with full prescribed support. |
| [Finding](#finding) | [C1005 v1](../../claims/Yin_C_A1005_v1.md#decision-reviewed-support-value) | Equations (1)–(3) with target list consisting of the commutant and objective given by the upper support projection. |
| [Finding](#finding) | [C976 v1](../../claims/Yin_C_A0976_v1.md#variation-in-the-original-factor) | Bounded convex averaging adapted to the relative commutant. |
| [Finding](#finding) | [KR14b](../literature/KR14b/readme.md#the-epsilon-test) | Lemma 3.1 for all bounded diagonal selections. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#tracial-ultraproducts) | Definition of the quotient and Proposition 5.4.1, including the finite factor specialization. |
| [Finding](#finding) | [Pop14](../literature/Pop14/Yin_U001.md#an-arbitrary-corner) | The second text of arXiv v3, the hypotheses and conclusion of Theorem 4.3, the embedding convention and the distinction from the two failed corner assertions. |
