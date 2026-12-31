---
author: Yin
---
# Finite radii for integral ranks and logarithmic bounds

## Finding

At 2026-12-31T22:14 UTC I independently reviewed the entire statement and argument of [C2829 v1](../../claims/Yin_C_A2829_v1.md#statement) for Yin.
I had no role in developing the proof.
I received the fixed mathematical texts listed below and the Task contract, with no prior findings or development discussion.
I found the estimates, all three equivalences and the conditional sequence assertion valid on the stated inputs.

In C1593 with denominator one and \(\eta=1/2\), the valid tests are among the used tests and the threshold permits \(e=2\beta\), including at zero.
Its choice of \(\xi\) gives \(0\le q<1/4\) independently of a lower bound for positive increments.
C2827 applies before selection to every possible pair and every rank test.
Padding by identity coordinates preserves the trace law, and \(\alpha^{1/j}\le\alpha^{1/J}\) for \(J\ge j\) and \(0\le\alpha\le1/2\).
Write \(t=M\alpha^{1/J}\).
For \(t\le\gamma\), the nearest integer to \(q\) is zero, so \(q\le d(Y)+d(Z)\le2t\).
Thus \(e+q\le4t\), and rounding the ranks in the formula for \(f\) costs at most its absolute coefficient sum times \(t\).
For \(t>\gamma\) each positive singular value contributes at most \(u\) to the sum of the two clipped costs, giving a bound by the smaller matrix dimension times \(u\).
These estimates give computable constants in (1), with \(J=1\) available for integral tests without parameters.
Monotone convergence at zero error allows infinite costs on the right.

A flagged subgroup has finitely generated image with finite abelianization, hence trivial image in each locally indicable quotient in succession.
At the last step its generators have length at most \(D\) in the chain case, including height zero.
The short subgroup condition therefore forces triviality.
For the scalar estimate one may take minors from the entire finite list after replacing the words by the identity, before checking flags.
A nonzero maximal minor at the specialization bounds the product of the positive singular values from below, and the polynomial norm bound controls the positive logarithms.
Rank zero contributes nothing.

On the replicated marking, coordinate projection cannot increase word length and sends a flagged subgroup to one with finite abelianization.
Short kernel words project into the old short kernel subgroup, and the maximum length on a power preserves the terminal bound of a chain.
These observations preserve the respective hypotheses at the same radius and work also in the torsion-free class.
At the radius returned by C1593 for an integral test on that marking, each used auxiliary rank is the ordinary integer rank of a scalar matrix because the flagged words evaluate to the identity.
Thus C1593 (3) gives \(\alpha<\delta\) for any rational \(0<\delta<\min(1,(\epsilon/C)^J)\) at a computable common radius.
Exact rank instead follows under assertion 1 by zero padding and taking the maximum of finitely many template radii and the original radius.
This yields (2) simultaneously in the parameters, with no dependence on the chain height.
The two weaker finiteness assertions then follow by specialization.

C2824 covers the quotient and chain converses.
For tuples, the row increments lie in \([0,1]\) and telescope from zero, so nonintegrality allows a single row position with \(0<q_i<1\) along a subsequence.
The projection formula, fixed divergent input and graph comparison in C2824 need only \(\theta_i=q_i(1-q_i)^{i-1}>0\) for divergence at each site.
The original rank failure supplies the premise for its torsion-free input when needed.
The separate mark \(V^i\) keeps the reading expression fixed and contributes no old letters when collecting the shifts.
After the cyclic and free quotient images vanish, each old coordinate of a short generator uses at most \(i\) old letters.
The old tuple condition kills each coordinate image of the flagged subgroup.
The closed walks on the list side lie together in the free factor by the prefix bound \(i/2\) and the minimum nonzero conjugate power length \(2i+1\).
That image also vanishes.
For the resulting fixed integral template the estimate at fixed \(u\) loses its error as the radii grow, leaving a bound independent of \(u\) before taking the supremum in (3).

I checked the cited interfaces on the supplied inputs, taking their underlying results as given.
This review covers neither their underlying source chains nor completion of A0006 v2.
The equivalences decide no instance of the hypothesized rank failure.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2829 statement](../../claims/Yin_C_A2829_v1.md#statement) | All quantifiers, (1)–(3) and the three settings in both group classes. |
| [Finding](#finding) | [C2829 argument](../../claims/Yin_C_A2829_v1.md#argument) | Whole proof, including effective constants, powers, the converse and the order of limits. |
| [Finding](#finding) | [C1591 statement](../../claims/Yin_C_A1591_v1.md#statement) | Word flags and generated subgroup only. |
| [Finding](#finding) | [C1593 statement](../../claims/Yin_C_A1593_v1.md#statement) | Finite lists and arbitrary accuracy at denominator one. |
| [Finding](#finding) | [C1593 argument](../../claims/Yin_C_A1593_v1.md#argument) | Finite realization, selection and estimates (5)–(6). |
| [Finding](#finding) | [C2827 statement](../../claims/Yin_C_A2827_v1.md#statement) | Uniform rank control by integral tests on powers. |
| [Finding](#finding) | [C2794 statement](../../claims/Yin_C_A2794_v1.md#statement) | Length and chain hypotheses in (1). |
| [Finding](#finding) | [C2824 statement](../../claims/Yin_C_A2824_v1.md#statement) | Quotient and unbounded-height chain converses and conditional sequences. |
| [Finding](#finding) | [C2824 argument](../../claims/Yin_C_A2824_v1.md#argument) | Projection, list kernel, reading and divergence through (5) as used for tuples. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and comparison of scope only. |
