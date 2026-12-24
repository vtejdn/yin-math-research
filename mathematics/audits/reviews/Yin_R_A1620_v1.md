---
author: Yin
---
# Independent review of the retention threshold for two free factors

## Finding

At 2026-12-24T12:53 UTC I independently checked the full [C1660 proposal](../../claims/Yin_C_A1660_v1.md#decision-initial) of 2026-12-24T12:51 UTC for Yin.
As a separate agent outside proof development, I received the fixed proposal, its mathematical prerequisites and the applicable rules, without development dialogue, defenses or prior findings on the submission.
I found no mathematical gap in the threshold, the branch conclusions or the extremal examples.

Positivity identifies the kernel on retained sites with the intersection of those sites with the kernel of \(R_1\vee R_2\).
The faithful expected trace in [C1414](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) makes zero sampled nullity equivalent to almost sure injectivity there.
By C1657 the zero set is a closed initial interval containing zero, and the sampled rank is at most \(\tau(R_1\vee R_2)\le p_1+p_2\).
The full sampling formula of C1659 settles \(p_1+p_2\ge1\), including equality.

For \(0<q<q_*\), C1658 evaluates the variational expression at the actual branch probabilities.
If \(u_2>0\), its value zero forces \(f_1(qu_2)=f_2^*(u_2)>0\) by C1657, since \(\Phi_{1-p_2}\) has positive derivative away from zero for \(p_2<1\).
For \(p_2=1\) the projection is identity, so \(f_2=0\), \(f_2^*(v)=v\) and \(h_2=0\).
Convexity gives \(f_1(q'u_2)\ge(q'/q)f_1(qu_2)\) for \(q<q'\le q_*\), contradicting the maximum formula even if \(q'=1\).
The other direction uses the symmetric maximum.

For \(p_1+p_2<1\), ordering the traces as in C1660 gives \(a>1\), \(a>b>0\) and \(a q_0^2=b\).
For \(b\le1\) the tangent bound for the first term of \(D'\) is strict at every positive argument, including when \(b=1\).
For \(b>1\) the numerator of the logarithmic derivative of the ratio in C1660 increases from a negative value to \((b-1)(1-q_0)>0\).
Thus the ratio crosses one exactly once in the interior, from below, and \(D'\) decreases then increases to a value at most \(q_0-1<0\).
In both cases \(D(v)<0\) for \(0<v\le1\).
At \(q_0<1\) this forces \(u_2=0\) by C1658 (3), and \(h_1(0)=0\) because the root column is nonzero.

For the finite averages the projected columns on each factor coincide, so both comparison bounds are equalities for all arguments.
This proves maximality at every retention probability for the specified traces.
Substituting \(p_i=1/m_i\) gives (2), with strict positivity above the threshold from the second derivative \(a q^2-b>0\) at zero, except that two factors of order two already give \(q_*=1\).

I checked the cited interfaces against their arguments.
In particular C1659 obtains its reverse inequality by keeping the exact kernel vectors on common sites of trace \(quv\), giving the intersection bound \(f_1(qv)+f_2(qu)-quv\) at the supporting slopes.
Its extension to both endpoints uses the uniform Lipschitz bound in C1657.
The [initial decision of C1659](../../claims/Yin_C_A1659_v1.md#decision-initial) records an open assessment.
Adoption of C1660 requires proved support for this same variational formula.
The local references cover the substantive inputs, and I found no additional source obligation in the comparison or examples.
This finding concerns C1660 and its interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1660 statement](../../claims/Yin_C_A1660_v1.md#statement) | Both threshold bounds, almost sure injectivity, the exact range of asserted branch vanishing and the finite averaging examples. |
| [Finding](#finding) | [C1660 argument](../../claims/Yin_C_A1660_v1.md#argument) | Whole proof, including both scalar cases, critical and full sampling, sharpness and maximality. |
| [Finding](#finding) | [C1657](../../claims/Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) | Sampled rank, supporting slopes, conjugate bounds and equality for averages. |
| [Finding](#finding) | [C1658](../../claims/Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) | Branch identities (2) and (3) at interior retention probabilities. |
| [Finding](#finding) | [C1659](../../claims/Yin_C_A1659_v1.md#statement) | Both variational maxima in (2) on the closed interval and the full sampling formula. |
