---
author: Yin
---

# The threshold used in the tailored game reduction

<a id="bcv24-u001"></a>

For [A0007](../../../tasks/Yin_T_A0007_v1.md#contract) the only nonhalting conclusion needed in [C495](../../../claims/Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) is that the synchronous quantum value is less than one.
The main agent for Yin inspected [arXiv v1](readme.md#yin), pp. 15–20, 25–29 and the deduction on pp. 32–33 on 13 December 2026 UTC, following the endpoint question raised in the independent review.
This is a statement and selected proof inspection.
It accepts the compression and verifier construction results of the authors without a full review of their proofs.

## Strategy and effective input

In Definitions 2.16–2.21 on [pp. 15–16](../../../literature/pdf/BCV24.pdf#page=15), a strategy uses one projective measurement per question in a common finite dimension.
The distribution on the pair of answers uses the normalized trace of the product of their projections.
The quantum value is the supremum of the winning probabilities over all such strategies and dimensions.
By Definitions 2.24 and 2.27 on [pp. 17–18](../../../literature/pdf/BCV24.pdf#page=17), the readable assignment selects a finite list of parity tests, and in a Z-aligned signed permutation strategy all readable observables are diagonal.
Commutation along edges means the two measurement algebras for each sampled pair commute.

[Theorem 2.31 on p. 20](../../../literature/pdf/BCV24.pdf#page=20) gives a computable game from the machine.
For a halting machine it supplies a perfect strategy of this special kind with edge commutation.
The [verifier definition on pp. 26–27](../../../literature/pdf/BCV24.pdf#page=26) supplies more than a sampling oracle.
One may enumerate the finite computation tree of the bounded sampler, then the lengths, readable variables and controlled parity tests for the finitely many relevant inputs.
This uses the halting guarantees for the verifiers in the construction of the game, as in the [proof on p. 32](../../../literature/pdf/BCV24.pdf#page=32).
No decision on whether an arbitrary input machine satisfies these guarantees is needed.

## The endpoint in the nonhalting case

Theorem 2.31(3) states a strict upper bound \(1/2\) in the nonhalting case.
[Definition 2.52 on p. 28](../../../literature/pdf/BCV24.pdf#page=28) defines \(E(G,\nu)\) to be the least dimension attaining value at least \(\nu\), with infinity if no such strategy exists.
In the [last step on p. 33](../../../literature/pdf/BCV24.pdf#page=33) the authors obtain \(E(G_M,1/2)=\infty\) and infer the strict bound for the supremum.
The displayed inference alone gives
\[
           \operatorname{val}^*(G_M)\le 1/2.
\]
A set of values strictly below \(1/2\) may have supremum \(1/2\).
This identifies a missing justification at the strict endpoint in that argument.
It does not exhibit a machine for which the strict conclusion is false.

In more detail, for the nonhalting machine the game at each index agrees with the corresponding compressed game by equation (11).
By [Theorem 2.53 on p. 29](../../../literature/pdf/BCV24.pdf#page=29) and (12), the threshold dimension at \(n\ge C\) is at least the threshold dimension at \(2^n\) and is bounded below by a quantity tending to infinity with \(n\).
Iterating from \(C\) gives the infinite threshold dimension used above.
This deduction uses the stated compression theorem and the halting verifier construction as external inputs.

For the use in C495, a sequence of strategies of values tending to one would already give a finite-dimensional strategy of value at least \(1/2\).
Thus the argument needs only the weak bound, also the threshold reported by [BCLV24, Theorem 7.4 on p. 39](../../../literature/pdf/BCLV24.pdf#page=39).
The strict wording in C495 reports the statement of BCV24.
The strict endpoint is not a premise of the group conclusion.
The available arXiv record was v1 at this check.

## Constants in the final compression estimate

The same review prompted an additional check of [pp. 199–203](../../../literature/pdf/BCV24.pdf#page=199), at the level of combining the three value estimates.
Here \(c_1,c_2,c_3\) are the fixed positive integer constants introduced after (221), and \(\lambda,n\) are positive integers.
Write \(x=n\lambda\).
Take the question, answer and repetition estimates as inputs, with the time bound on \(A^{(2)}\) used in that passage.
Two intermediate choices as printed on pp. 202–203 need adjustment.

* With \(\epsilon_1=(2c_1)^{-16}\), the displayed \(C=(c_2/\epsilon_1)^{c_2}\) gives \(c_2 C^{-1/c_2}=\epsilon_1\).
  To obtain the stated bound \(\epsilon_1/2\) for all \(\lambda\), take \(C\ge(2c_2/\epsilon_1)^{c_2}\).
* For \(\epsilon_2(n)=(\epsilon_1/(2c_2 x^{c_2}))^{c_2}\) the factor in (228) is
  \[
                 A=c_3\epsilon_2(n)^{-c_3}
                   =c_3(2c_2 x^{c_2}/\epsilon_1)^{c_2 c_3}.
  \]
  The substitution on p. 203 omits the multiplier \(c_3\) in the exponent.
  Keeping it gives \(A=O_h(x^{c_2^2 c_3})\) for the fixed level \(h\).

These replacements suffice for the threshold estimate.
Indeed put \(T=T(A^{(2)};n,\cdot,\cdot)\le 2c_2 x^{c_2}\).
Inequality (228) is \(\log_2 A-K(n)/(AT)\le-1\).
Choose the integer \(c_0=c_0(h)\) in (221) large enough for
\[
                 c_0 x^{c_0}\ge (2+\log_2 A) A T
                                      \qquad(x\ge1).
\]
Such a choice follows from the preceding polynomial bounds, increasing the degree and the prefactor together.
The choice retains exactly the prescribed form of \(K\).
The repetition threshold in (227) is then at most \(1/4\), which suffices for (229) at \(1/2\).
In fact the same comparison of threshold dimensions works at \(1/4\) on the compressed side of (229).
This extra margin concerns the choice of constants in the construction and is unnecessary for C495.
These calculations address the two substitutions, without a separate verification of all the inputs to Theorem 7.1.

## The dimension factor after detyping

A second review led to this additional comparison of the question reduction on [pp. 94](../../../literature/pdf/BCV24.pdf#page=94), [103–105](../../../literature/pdf/BCV24.pdf#page=103), [110](../../../literature/pdf/BCV24.pdf#page=110) and [129](../../../literature/pdf/BCV24.pdf#page=129).
Theorem 4.36 states preservation of perfect Z-aligned strategies.
Its proof on p. 129 explicitly follows perfect strategies commuting along edges through padding, Theorem 4.24 and Corollary 4.42.
This is the stronger completeness property used on p. 202.

For the other direction, take the dimension estimates of Corollary 4.43 and Theorem 4.24(3) as inputs.
Corollary 4.43 changes a loss \(\epsilon\) to \(O_h(\sqrt{\epsilon})\) at the same dimension, under the type-loop hypothesis checked in the application on p. 129.
For code dimension \(k=2^{\lambda n}\) and unnormalized distance \(d\) there, \(1+k^2/d^2\) is bounded by the stated relative distance estimate.
Keeping the factor from Theorem 4.24(3) yields the dimension lower bound with multiplier
\[
           2^k\big(1-O_h(\sqrt{\epsilon})\big)
\]
and input loss \(O_h(\epsilon^{1/16})\).
The intermediate display on p. 129 omits the multiplier.
Direct substitution justifies the formula above and does not by itself give the stronger \(2^k(1-c\epsilon)\) in Theorem 4.36.
For (225) one can fix \(\epsilon_1>0\) sufficiently small depending only on \(h\) that the multiplier is at least \(2^{k-1}\) and the input success threshold at least \(1/2\).
Use this smaller fixed \(\epsilon_1\) also in the choices of \(C,\epsilon_2\) and \(K\) above.
The polynomial estimates still hold.
This addresses the use in (225), leaving the sharper error dependence unasserted here.

The bounded verifier for this invocation of Theorem 4.36 is the original \(V\), as specified on p. 105.
The runtime bound on indices in [Definition 2.50 and footnote 28](../../../literature/pdf/BCV24.pdf#page=27) starts at two.
Definition 4.33 prints a bound for all indices, although it describes the associated games for \(n\ge2\).
The comparison on p. 129 concerns indices \(2^n\) with \(n\ge2\).
For the sampling convention, Remark 4.32 on p. 103 gives the finite uniform seed and the two marginal procedures.
The scope of this check is the indicated interface between estimates and the effective data, without a new proof of any of the three compression ingredients.
