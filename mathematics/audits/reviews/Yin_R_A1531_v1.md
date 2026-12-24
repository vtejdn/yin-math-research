---
author: Yin
---
# Independent review of the dimension bound for translated intersections

## Finding

At 2026-12-24T04:08 UTC an isolated agent with no role in the proof development independently checked [C1571 v1](../../claims/Yin_C_A1571_v1.md#decision-initial) through the initial decision of 2026-12-24T04:06.
The agent read the fixed proposal, the indicated arguments of C1569 and C1570 through their initial decisions, and the invoked free unitary and discrete coefficient results of C883.
No proposer dialogue, defenses, development notes or prior review of the proposal were supplied.

**The full stated result passes mathematical review.**
The conditions on the translates and coefficients matter even in the introductory description.
Distinct scalar phases acting on the same complex line would violate the unweighted estimate without orthogonality.
The division ring specialization covered here uses a unital complex division subalgebra closed under the involution and normalized as in the statement.

### Coefficients and weights

For a column \(v\) orthogonal to the preceding range, \(v(v^*v)^\dagger v^*\) is the projection onto \(vE\) over \(E\).
The formula follows by multiplying by \(v\) and using the relative inverse on the support of \(v^*v\).
Strict inclusion of projection ranges increases trace, so the bounded discrete ranks give a maximal finite list spanning the entire submodule.
The complement of a kernel thus presents the image, and mutually inverse coordinate maps preserve dimension by equality of the ranks of the two projections they identify.
This covers arbitrary submodules \(Z_i\).

Taking adjoints of the two presentations places the stack of \(z_i^*\) in the ranges of the first stack and the left translate by \(D\) of the second.
The right supports of the coefficient stacks are bounded by \(e_X,e_Y\), giving the two trace bounds.
For each nonzero \(f_i\le e_i\), injectivity on the coefficient module supplies a nonzero column of \(z_i f_i\).
Its adjoint is a row of the restricted stack, so \(r(fK)\ge\delta_*\).
Consequently every candidate denominator is positive after discarding zero terms.
The grid gives finitely many possible ratios even with real weights.
For \(g\le f\), the closure of the image of \(gfP\) is that of \(gP'\), which proves the comparison used in (3).

### The corner test and the limit

Let \(F\) be the sum of the \(m_i\) input copies of \(f_i\) in the full rectangular test.
For a nonempty test, C883 supplies a maximizing projection \(q\) over \(E\) for the full input, since the coefficient matrices are over \(E\) and the separate tensor factor uses distinct free Haar generators.
Write \(g_i\le f_i\) for the span projection of the images of \([Fq]\) in its copies of block \(i\).
These projections belong to the matrix rings over \(E\).
With \(g=\bigoplus_i g_i\), the combined coefficient image on \(q\) has dimension
\[
 l r(P'g)\ \ge\ \sum_i m_i\mathrm t(g_i)
 \ \ge\ r(Fq)\ \ge\ \mathrm t(q)-\mathrm t(1-F).
\]
The equality of the image dimension with the left side uses a separate coefficient for every output row block and input copy.
The first inequality uses (3) and \(m_i/l\le c_i\), and the last uses the kernel of \(F\) on \(q\).
The full kernel therefore has precisely the dimension of its known summand \(1-F\), proving injectivity on \(F\).
The empty test is vacuous.

In the volume estimate the repeated change of basis acts on \(F\) and intertwines with the block inclusions because the free generators act on the other tensor factor.
The kernel term on the output corner is \(-2T(l\mathrm t(P')-\mathrm t(F))\) in the undivided trace logarithm.
Injectivity on \(F\) removes the atom at zero from the input spectral measure there, so the regularized logarithm divided by \(T\) has trace tending to zero by bounded convergence.
For each fixed test the resulting lower limit for the normalized functional is at least \(-2(\mathrm t(P')-\mathrm t(F)/l)\).
Approximating the \(c_i\) from below after this limit gives the needed uniform sublinear bound.
Each descent increment \(H\) in the corners has norm at most one and gives a decrease of at least \(\mathrm t(H^2)/4\).
After \(m\) steps the change of basis and its inverse have norm at most \(e^{m/2}\), so the mean squared errors tend to zero.
Removing the left polar unitaries preserves the errors.
This verifies the asserted subsequential convergence with the unnormalized corner traces.

### Trace and group conclusions

The change of basis is invertible on \(f\), preserving \(r(fK)\).
Conjugation block by block puts \(D^*W fD\) over \(M\), and the common image lies under both projections in the trace product.
Compression to the first projection bounds its trace from below by the common dimension.
The cross terms vanish entrywise by the stated orthogonality.
The diagonal errors tend to zero against the varying positive contractions by trace Cauchy–Schwarz on finitely many blocks.
Since \(\mathrm t(V)\le\mathrm t(Q)\), division by \(\delta_*>0\) gives \(L\le\mathrm t(Q)\).
Testing the original ratio on all \(e_i\) and taking the supremum of finite subsums proves (1), including zero terms.

The inverse group elements give the required right translates and satisfy orthogonality.
A nonzero column has rank in \((0,1]\), and each entry has rank at most that of the column.
Only differences of the two finite supports can occur, and for the cyclic example each ordered pair contributes once, including multiplicities at a common shift.
A zero product gives the asserted dependence among nonzero translates of the first factor.
In the domain direction, compression to \((\operatorname{supp}x)F\) fixes the \(|F|\) independent vectors and has constant diagonal \(r(x)\) by right translation invariance.
The ratio \(|(\operatorname{supp}x)F|/|F|\) tends to one along the left Følner net, proving full rank.

**Source scope.**
The cited project interfaces suffice, taking C883 at its established scope and checking the needed arguments of C1569 and C1570 directly.
The implication from algebraic injectivity to full regular rank for amenable groups is a known zero-divisor result.
Its attribution needs a matching source locator beyond the supplied inputs.
The local compression argument proves the needed implication independently.
This review covers neither Task completion nor independent reinspection of the sources underlying C883.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1571 statement](../../claims/Yin_C_A1571_v1.md#statement) | All module and rank hypotheses, arbitrary sums, group consequences, sharpness and the Følner equivalence. |
| [Finding](#finding) | [C1571 argument](../../claims/Yin_C_A1571_v1.md#argument) | Whole proof including projection presentations, the corner modification, trace comparison and both directions of the group test. |
| [Finding](#finding) | [C883](../../claims/Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Applicability of the full rectangular free unitary kernel formula and the maximizing projection over discrete coefficients. |
| [Finding](#finding) | [C1569](../../claims/Yin_C_A1569_v1.md#decision-initial) | Bounded logarithmic volume identity, descent derivatives and trace comparison on the common image. |
| [Finding](#finding) | [C1570](../../claims/Yin_C_A1570_v1.md#decision-initial) | Sufficiency of the block projection inequalities via the pencil, the volume bound and descent as used on corners. |
