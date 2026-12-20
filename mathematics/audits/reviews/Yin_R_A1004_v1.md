---
author: Yin
---

# Central spectral variables, matrix ranks and the two probabilities

## Finding

At 2026-12-20T22:14 UTC I completed the initial independent review for Yin of the full [statement](../../claims/Yin_C_A1045_v1.md#statement) and [argument](../../claims/Yin_C_A1045_v1.md#argument) of [C1045 v1 registered at 2026-12-20T22:09 UTC](../../claims/Yin_C_A1045_v1.md#decision-initial).
I worked in a separate agent context and took no part in proof development.
I received the fixed claim, its mathematical inputs, the applicable rules and human scope, with the Task contracts below available for comparison.
I checked the argument and its inputs before comparing the reviews of the dependencies.
I received no proposer discussion, defense or earlier finding on C1045.

**Mathematical conclusion.**
The proof establishes (1), (2), all the criteria, the simultaneous assertion for each countable list, the ICC application and the diffuse example.
I found no missing inference.
The two probability spaces play different roles even though the same clopen tests give the same numbers.

### The two representations and the joint variable

Both actual star-regular closures satisfy the generation and faithfulness conditions in JZ19, Theorem 6.3.
Agreement on all matrices over \(R\) gives the isomorphism over \(R\).
Corollary 6.2 also gives matrix rank preservation on the closures by the fixed rank differences over \(R\).
For a finite matrix the rank of the difference is bounded by the sum of the entry errors in rank.
Thus C1024 gives a rank-preserving extension to the completions, with all matrix values preserved.
Ring operations and adjoints pass to rank limits by the product bounds and adjoint invariance, and the relative inverse identities force the map on the dense regular ring.

For \(x=\Phi(f)\) both \(x\) and \(x^*\) commute with \(\pi(R)\) in the affiliated algebra.
Consequently \(d=(I+x^*x)^{-1}\) and \(xd\) commute there with the same generators.
They are bounded by polar decomposition and so lie in \(Z(N)\) since \(\pi(R)\) generates \(N\).
The positive \(d\) has zero kernel, giving \(x=(xd)d^{-1}\) in \(L^0(Z(N))\).

The compact spectrum of the unital \(C^*\)-algebra of bounded transforms is metrizable since the countable coordinates separate characters.
The trace gives a regular probability there.
Regularity gives density of continuous functions in the trace \(L^2\), and the real and imaginary coordinates generate the Borel sets.
Their spectral projections thus yield the full multiplication algebra by bounded measurable functions modulo null sets.
The tracial representation of the generated von Neumann algebra on this space is faithful by restriction of the faithful trace.
For \(w=xd^{1/2}\) one has \(I-w^*w=d\), so the inverse transform \(w/\sqrt{1-|w|^2}\) is finite almost everywhere.
Countability permits one full set for all inverse transforms, field equations, adjoints and equations \(f f^{-1}=1\) for \(f\ne0\).
These give precisely the Borel conditions for a unital involution-preserving embedding.
No separability of \(N\) is needed.

An embedding of the countable \(F\) extends by matching transcendence bases of cardinality \(|\mathbb C|\) over the two countable fields and extending to their algebraic closures.
In C1042 the twisted evaluation on \(b\) gives \(\gamma^{-1}(\sum_i\alpha(f_i)c_i)\).
This checks the inverse in the convention for \(r^\gamma\) and gives the prime \(m(\alpha)\) independently of the extension.
The extension to all of \(\mathbb C\) need not preserve conjugation.

### All central cuts and the two measures

The center assumption and C1024 make \(E\) simple, regular and complete for a faithful rank.
Evaluation on \(S\) is well defined over \(\mathbb Q\) by commutation with the second scalars.
For every nonzero \(q\in\operatorname{Proj}(Z(N))\) it gives a unital map into the affiliated algebra of \(qN\) with unit \(q\).
The summed trace divided by \(\tau(q)>0\) pulls back to a normalized rank \(\widehat\rho_q\) on \(S\).
C1023 for the unchanged center \(F/F\) forces \(\widehat\rho_q|_E=r\).
Thus its restriction \(\rho_q\) to \(T\) belongs to the same fiber for every such \(q\), even outside the algebra of the joint variable.
The range projection cuts by \(q\), giving \(\rho_q(V)=\tau(qz(V))/\tau(q)\).

Use C1034 with \(K=F\), \(A=B\) via the first factor and \(S=E\otimes_F B\).
All positive powers of the image of \(b\) have support \(q(I-p_b)\) by central functional calculus.
This gives the square identities, hence the integral formula for the cut rank and \(P\rho=\rho\) at \(q=I\).
For its constructible probability \(\mu_q\) and the ordinary joint law \(\lambda_q\) under the normalized cut trace,
\[
 \mu_q(D(b))=\frac{\tau(q(I-p_b))}{\tau(q)}
            =\lambda_q\{\alpha:b\notin m(\alpha)\}.
\]
The cut law is well defined since the cut trace on the joint algebra is dominated by \(\tau/\tau(q)\).
The event on the right uses only finitely many ordinary coordinates.
Products give intersections of principal opens, so inclusion-exclusion extends agreement to all finite Boolean combinations, which exhaust the clopens by compactness.
For each fixed \(V\), continuity of the residue rank in C1034 gives a sequence of such step functions converging uniformly, using finite clopen partitions with oscillation tending to zero.
Pullback gives Borel functions converging uniformly to \(s_\alpha(V)\).
Thus the integrals agree for every cut without assuming that \(\alpha\mapsto m(\alpha)\) pulls back arbitrary open sets to Borel sets.
The trace pairing of \(z(V)-s_\alpha(V)\) with every central projection vanishes.
The two sign projections and faithfulness give the operator equality in (1), then the scalar identity by taking the trace.

### Uniform recovery and extremality

Each clopen pullback has a projection given by a finite Boolean combination of the \(p_b\), proving one inclusion in (2).
For the reverse inclusion apply C1040 with the epic map \(R\to D\) from JZ19, Proposition 6.1, the rank-dense inclusion \(D\to E\), base \(\mathbb Q\) and second algebra \(\mathbb C\).
In approximating \(b\), replacing its first entries by elements of \(D\) costs at most the sum of their rank errors on every cut because the restriction to \(E\) is fixed.
The matrix rank difference formula therefore gives the same \(W,C\) for all \(q\) at each accuracy.
The error on a cut equals the normalized trace against \(q\) of
\[
             h=I-p_b-z(W)+r(C)I .
\]
Either strict spectral cut \(h>\epsilon\) or \(h<-\epsilon\), if nonzero, contradicts the estimate on that very cut.
Thus \(\|h\|\le\epsilon\) and \(p_b\) is a norm limit of elements of the left algebra.

C991 applies to the complex unital star image \(\pi_{\mathbb C}(T)\) generating \(N\).
Every image matrix lifts entrywise, so (2) recovers the von Neumann algebra generated by the central projections of its completed regular closure.
Each positive-weight summand of a convex splitting on \(T\) vanishes on the kernel of \(\pi_{\mathbb C}\).
The sum of entry ranks bounds the rank of a matrix in that kernel, so each summand descends independently of representatives.
Surjectivity preserves distinctness on pullback.
C991 therefore tests extremality among all normalized ranks on \(T\) by scalarity of the algebra in (2), equivalently triviality of every \(p_b\).

### Minimality, simultaneous tests and the example

C1042 reflects pointwise order, and \(B\) is countably generated over the second \(\mathbb C\).
C1041 therefore tests minimality of this fixed point of \(P\) by full constructible mass on maximal ideals.
For fixed \(f\), the clopens defined by \(f\otimes 1-1\otimes c=0\) are disjoint for distinct \(c\).
Every compact subset of their open union lies in a finite subunion.
Regularity gives the supremum of the finite sums of their masses, precisely the total atomic mass of \(\Phi(f)\) by the displayed cut formula.
The intersection of the unions over countably many \(f\) is exactly the maximal ideals by the scalar residue field assertion in C1041.
This verifies both directions without using uncountable additivity.

Under extremality each individual atom has mass one if present.
Pure atomicity then gives a scalar variable by faithfulness.
Conversely scalar variables define a single embedding in \(Y_*\), giving both properties.
C1042 gives minimality and extremality of \(r_{\mathbb C}\), the rank of the identity embedding.
Distinct kernels give distinct restricted ranks by injectivity of restriction, proving the equality test.
For an extreme rank the scalar \(z(V)\) is \(\rho(V)I\), so (1) gives the promised simultaneous equality by a countable intersection.
No single full set for all matrices is required.

In the ICC application equality on matrices over \(\mathbb ZG\) passes to \(\mathbb QG\) by a common nonzero integer denominator.
The group basis identifies \(T\) with \(\mathbb CG\).
The factor condition and countability give the hypotheses by C1024 and C1042, and C1025 identifies the real \(F(G)\) on that group.
The involution equation forces the images of its elements to be real.

In the example, discrete scalar rank gives \(D=E=\mathbb Q(a)\) and the coordinate generates the Lebesgue von Neumann algebra.
Nonzero rational polynomials are nonzero at \(a\) and invertible as affiliated functions of the coordinate.
This preserves the ranks from field elimination.
Each \(b\) becomes a quotient of polynomials with nonzero denominator, with a zero numerator or only finitely many zeros off the poles.
Every \(p_b\) is therefore trivial even though the coordinate has a diffuse ordinary law.
For \(f=a\) the union of the scalar-value clopens has constructible mass zero, confirming failure of minimality.

### Source coverage and scope

I checked [JZ19, journal pp. 492–493](../../literature/pdf/JZ19.pdf#page=29), including Corollary 6.2 and the argument of Theorem 6.3, with the recorded proof of epicity in the source unit.
In the undated 338-page Anantharaman–Popa draft I checked [Appendix A.1, p. 311](../../literature/pdf/AP18.pdf#page=317), [§2.2, pp. 31–34](../../literature/pdf/AP18.pdf#page=37) and [§7.2, pp. 102–105](../../literature/pdf/AP18.pdf#page=108).
Gelfand representation, Proposition 2.2.1, the affiliated spectral calculus, Proposition 7.2.3 and Theorem 7.2.8 apply to the bounded coordinates and the closed operator products used here.
I used [BHV08, Appendix A.3](../literature/BHV08/readme.md#regular-probability-measures) for the trace probability on the compact spectrum.
I accept these inputs at the stated uses without a new audit of the full external proofs.
I found no unresolved source issue for this proof.

I compared the unchanged coverage of [R982](Yin_R_A0982_v1.md#finding), [R983](Yin_R_A0983_v1.md#finding) and [R984](Yin_R_A0984_v1.md#finding) on rank uniqueness, regular completion and ICC scalars, [R949](Yin_R_A0949_v1.md#finding) on extremality, [R993](Yin_R_A0993_v1.md#finding) on constructible integration, [R999](Yin_R_A0999_v1.md#finding) on uniform approximation, [R1000](Yin_R_A1000_v1.md#finding) on minimality and [R1001](Yin_R_A1001_v1.md#finding) on lifts and embeddings.
The result concerns the rank and spectral measure questions of [A0009](../../tasks/Yin_T_A0009_v1.md#contract).
It supplies no general integrality or denominator bound for [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract).
I make no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1045_v1.md#statement) | All hypotheses and conclusions, including both probabilities, both identities, all rank criteria, countable lists and the ICC application. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1045_v1.md#argument) | Whole argument from the ranked envelopes through arbitrary central cuts, uniform recovery, the two order questions and the diffuse example. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Proposition 6.1, Corollary 6.2 and Theorem 6.3 for the two actual regular closures. |
| [Finding](#finding) | [C1024](../../claims/Yin_C_A1024_v1.md#the-initial-ring-and-its-extensions) | Completeness, regularity, simplicity under the center hypothesis, bounded transforms and the factor case. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#central-spectral-variables) | Gelfand representation, bounded Borel calculus, affiliated operators and their algebra operations at the listed passages. |
| [Finding](#finding) | [C1042](../../claims/Yin_C_A1042_v1.md#statement) | Fiber, order isomorphism, fixed points of the integral map, distinct embedding ranks and the countable field case. |
| [Finding](#finding) | [C1023](../../claims/Yin_C_A1023_v1.md#statement) | Uniqueness among all normalized ranks on the unchanged completed ring and on residue field extensions. |
| [Finding](#finding) | [C1034](../../claims/Yin_C_A1034_v1.md#statement) | Constructible probabilities, continuous residue ranks, square identities and integration on every cut. |
| [Finding](#finding) | [C1040](../../claims/Yin_C_A1040_v1.md#arbitrary-other-factors) | Uniform form of (3) for the canonical tensor maps at the same fixed base rank. |
| [Finding](#finding) | [C991](../../claims/Yin_C_A0991_v1.md#the-rank-interval) | Central projections and the extremality equivalences on the generating complex image. |
| [Finding](#finding) | [C1041](../../claims/Yin_C_A1041_v1.md#order-reconstruction) | Scalar maximal ideals and full mass criterion in the pointwise order. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) | Real coefficient field on the original ICC group. |
| [Finding](#finding) | [BHV08](../literature/BHV08/readme.md#regular-probability-measures) | Riesz representation of the trace on the compact spectrum. |
