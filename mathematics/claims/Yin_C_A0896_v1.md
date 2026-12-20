---
author: Yin
---

# Continuous algebra maps into affiliated operators

A scalar continuity test on an algebra map recovers a star representation after one affiliated similarity.
In the tracial measure topology it also detects normality.
The resulting comparison of matrix ranks involves the induced trace on the source.

## Statement

### Two completions

Let \((\mathcal N,\sigma)\) be a von Neumann algebra with a faithful normal tracial state.
In each of the following settings let \(D\) be a unital complex subalgebra, with the same unit, dense in the indicated topology of \(B\).
Let \(\phi:D\to L^0(\mathcal N)\) be a unital complex algebra homomorphism, with no star assumption on \(D\) or \(\phi\).

1. If \(B\) is a unital \(C^*\)-algebra with its norm topology, continuity of \(\phi\) into measure is equivalent to
   \[
                         \phi(x)=S^{-1}\pi(x)S\quad(x\in D)           \tag{1}
   \]
   for some affiliated unit \(S\) of \(\mathcal N\) and a unital star homomorphism \(\pi:B\to\mathcal N\).
   The continuity test is equivalent to boundedness in measure of the image of the norm unit ball of \(D\).
2. If \(B=L^0(\mathcal M)\) with the topology of convergence in measure for a faithful normal tracial state \(\tau\), continuity of \(\phi\) into measure is equivalent to
   \[
                         \phi(x)=S^{-1}\widehat\pi(x)S\quad(x\in D)   \tag{2}
   \]
   for an affiliated unit \(S\) of \(\mathcal N\) and a normal unital star homomorphism \(\pi:\mathcal M\to\mathcal N\).
   Here \(\widehat\pi\) denotes its continuous star extension to \(L^0(\mathcal M)\).

Under the equivalent conditions of either case there is a unique continuous extension \(\Phi\) of \(\phi\) to \(B\).
The representation \(\pi\) is unique up to unitary conjugation in \(\mathcal N\).
In particular, for a continuous complex algebra isomorphism of the two affiliated algebras the inverse is automatically continuous and \(\pi\) is a normal star isomorphism.

### Matrices and central support

In case 2 put \(\rho=\sigma\circ\pi\), and let \(z\) be the central support of this normal tracial state, meaning the least central projection with \(\rho(z)=1\).
Then
\[
           \ker\Phi=(I-z)L^0(\mathcal M),\qquad
           \operatorname{rk}_\sigma \Phi(X)
                =(\operatorname{Tr}\otimes\rho)(s(X^*X))             \tag{3}
\]
for every rectangular affiliated matrix \(X\), using entrywise maps, support projections \(s\) and summed matrix traces.
The image is closed in measure and the restriction to \(zL^0(\mathcal M)\) is a homeomorphism onto the image.

In both cases, continuity is equivalent to the following test on \(D\) allowing arbitrary positive integers \(k_j\).
For \(X_j\in M_{k_j}(D)\) tending to zero in the corresponding topology, \(\phi(X_j)\) tends to zero in measure.
Here use the \(C^*\)-matrix norm in case 1 on the source and use the **normalized** matrix trace for all convergence in measure.
The forward implication holds on all of \(B\) using \(\Phi\).
In case 2 the reverse implication holds for all sequences in \(D\) exactly when \(z=I\), assuming forward continuity.

## Argument

### Recovering the involution

Continuity at zero of a linear map gives uniform continuity for the additive uniformities.
It implies boundedness in measure of the image of a norm unit ball by scaling, and the converse in case 1 follows by the same scaling.
In each case use [completeness and continuity of multiplication](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) to obtain the unique continuous extension \(\Phi\) as an algebra homomorphism.
For the source in case 1 use norm completeness.

For a continuous map, the images under \(\Phi\) of all unitaries of \(B\) in case 1 or of \(\mathcal M\) in case 2 form a group bounded in measure.
Indeed for any sequence of unitaries and scalars tending to zero the scaled inputs converge to zero in the source.
Failure of boundedness in measure would contradict convergence of their images by taking reciprocal thresholds as scalars.
By [C894](Yin_C_A0894_v1.md#decision-reviewed-stationary-metric) an affiliated unit \(S\) makes that group unitary.

Apply the [unitary span and polar argument](Yin_C_A0868_v1.md#algebra-homomorphisms) to the entire bounded source algebra.
For each self-adjoint contraction \(x\) the unitary \(u=x+i(I-x^2)^{1/2}\) gives \(x=(u+u^{-1})/2\).
Consequently the conjugated image of \(x\) is a self-adjoint contraction.
Linearity gives bounded images and star preservation on this algebra.
The resulting \(\pi\) is contractive also at all matrix levels, by applying the star identity and order to \(X^*X\).
Two such representations of the continuous extension are intertwined by a single affiliated unit.
Its squared modulus commutes with the first unitary image by intertwining also the inverses.
The bounded inverse of the identity plus that squared modulus has the same commutation property, hence so do all its spectral projections.
The modulus therefore commutes in the affiliated algebra and the polar unitary intertwines the representations.

In case 2 the conjugated extension remains continuous in measure by fixed multiplication.
If \(0\le x_i\uparrow x\) is a bounded increasing net in \(\mathcal M\), then \(\tau(x-x_i)\downarrow0\), hence \(x_i\to x\) in measure.
Its image increases to a bounded supremum in \(\mathcal N\) and converges to that supremum in measure by normality of \(\sigma\).
Continuity identifies the supremum with \(\pi(x)\), proving normality.

### A normal representation controls every matrix size

For a normal tracial state \(\rho\) on \(\mathcal M\), define
\[
        \omega(t)=\sup\{\rho(a):0\le a\le I,\ \tau(a)\le t\}.
\]
Then \(\omega(t)\to0\) as \(t\downarrow0\).
For projections this follows by contradiction, taking a sequence with summable \(\tau\)-traces but \(\rho\)-values bounded below by a positive constant.
The joins of its tails decrease to zero by the trace dimension inequality and faithfulness, contradicting normality of \(\rho\).
For positive contractions cut at a small fixed level \(b>0\), using
\(a\le bI+1_{(b,\infty)}(a)\) and \(\tau(1_{(b,\infty)}(a))\le t/b\).

Given a normal unital star homomorphism \(\pi\), take \(\rho=\sigma\circ\pi\).
For a projection \(E\in M_k(\mathcal M)\), the positive contraction \(a=k^{-1}\sum_i E_{ii}\) gives
\[
            (\operatorname{tr}_k\otimes\rho)(E)
                 \le\omega((\operatorname{tr}_k\otimes\tau)(E)),
            \qquad \operatorname{tr}_k=\operatorname{Tr}_k/k .
\]
Normality and star preservation give spectral calculus on bounded matrices, by first using continuous functions and then monotone limits for the upper tail projections.
Apply the inequality to \(E=1_{(s,\infty)}(|X|)\).
This proves continuity on the bounded algebra and hence defines \(\widehat\pi\) by completion, since bounded truncations are dense and the involution is continuous in measure.
For each fixed size this extension acts entrywise, by writing a matrix as a sum of its entries times the matrix units.
For affiliated \(X\) the same upper tail identity holds.
Indeed \((I+X^*X)^{-1}\) is bounded, its image is the bounded resolvent of \(\widehat\pi(X)^*\widehat\pi(X)\) by the inverse identity, and its spectral projections recover the required tails.
Thus the comparison by \(\omega\) holds at all sizes with no change of modulus.
The same reasoning applies to right supports of rectangular matrices using the column size.

This proves sufficiency in (2) before the fixed similarity.
Sufficiency in (1) follows from contractivity.
At each size \(k\) the ampliations \(I_k\otimes S^{\pm1}\) have the same normalized singular distributions as the original operators.
Multiplication by them preserves convergence to zero in measure in either direction by the [uniform product estimates](Yin_C_A0766_v1.md#families-of-affiliated-matrices), whose rank cuts use only the normalized trace here.
This proves sufficiency including the varying matrix assertion, whose converse contains the scalar test.
It also justifies the use of the same continuous extension in comparing two realizations.

### Kernel, range and ranks

The null projections for \(\rho\) are exactly the projections killed by \(\pi\) by faithfulness of \(\sigma\).
Their join \(e\) is null since a finite join is the support of the sum and arbitrary joins are increasing limits of finite joins.
The projection \(e\) is invariant under every unitary conjugation by traciality, hence central.
Its complement is \(z\), and \(\rho\) is faithful on \(z\mathcal M\).
The right support identity proves the kernel formula.
It also proves the rank formula before similarity.
Multiplication on either side by an affiliated unit preserves rank, by the [solution modules and polar support dimensions](Yin_C_A0837_v1.md#systems-on-affiliated-columns), giving (3).

On the central summand \(z\) interchange the two faithful traces in the argument with \(\omega\), normalizing the restriction of \(\tau\) there.
The trace renormalization is by one fixed factor, so convergence in measure is reflected there even for varying matrix sizes.
It follows that \(\Phi\) restricts to a homeomorphism as claimed, with closed range by completeness.
If \(z\ne I\), approximate \(I-z\) in measure by a sequence from \(D\).
The images converge to zero and the inputs do not, so even scalar reflection fails.

Finally if \(\Phi\) is bijective, \(z=I\) and \(\widehat\pi\) is bijective.
Its inverse preserves the involution algebraically.
For \(y\in\mathcal N\) with preimage \(x\), the positivity of \(\|y\|^2 I-y^*y\) pulls back by taking a square root and applying the inverse star map.
Thus \(x^*x\le\|y\|^2 I\), so \(x\in\mathcal M\).
This makes \(\pi\) a normal star isomorphism, with normal inverse by order.

## Current assessment

[Selected decision](#decision-reviewed-continuous-maps)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:37 |
| status | open |
| reason | Check the recovery of the involution from a scalar continuity test, the induced trace and all matrix sizes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Dense unital algebras in a norm or tracial measure completion, normal representation, kernel and range, arbitrary matrix tests, rank and algebra isomorphisms. |
| argument | [Argument](#argument) | Stationary group unitarization, bounded unitary span, continuity on increasing nets, uniform comparison through diagonal averages, spectral supports and central reduction. |
| dependency | [C894](Yin_C_A0894_v1.md#decision-reviewed-stationary-metric) | Unitarization of the full unitary image without a common projection assumption. |
| dependency | [C868](Yin_C_A0868_v1.md#algebra-homomorphisms) | Unitary span and the polar intertwiner. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts with normalized traces. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Invariance of tracial rank under invertible changes. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Tracial measure completion and continuous algebra operations. |

### Decision reviewed-continuous-maps

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:42 |
| status | proved |
| reason | The whole unitary image is bounded in measure and has an intrinsic metric. The diagonal average of each matrix projection reduces comparison of traces to a positive contraction of the original algebra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Dense unital algebras in a norm or tracial measure completion, normal representation, kernel and range, arbitrary matrix tests, rank and algebra isomorphisms. |
| argument | [Argument](#argument) | Stationary group unitarization, bounded unitary span, continuity on increasing nets, uniform comparison through diagonal averages, spectral supports and central reduction. |
| dependency | [C894](Yin_C_A0894_v1.md#decision-reviewed-stationary-metric) | Unitarization of the full unitary image without a common projection assumption. |
| dependency | [C868](Yin_C_A0868_v1.md#algebra-homomorphisms) | Unitary span and the polar intertwiner. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts with normalized traces. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Invariance of tracial rank under invertible changes. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Tracial measure completion and continuous algebra operations. |
| support | [AK21](../audits/literature/AK21/readme.md#yin) | Prior stronger automatic continuity and ring isomorphism statement in type II₁, for comparison only. |
| review | [R853](../audits/reviews/Yin_R_A0853_v1.md#finding) | Independent check of both equivalences, extension under their conditions as made explicit in the text, reflection of convergence, the induced trace and all consequences. The isomorphism attribution is recorded separately. |
