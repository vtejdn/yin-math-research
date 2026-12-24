---
author: Yin
---
# Sparse nullity and the strict improvement in retention on a torsion-free factor

## Finding

At 2026-12-24T12:54 UTC I independently checked the full [C1661 proposal](../../claims/Yin_C_A1661_v1.md#decision-initial) for Yin.
I was the reviewing agent in an isolated context and took no part in developing the proof.
I read the statement and argument followed by the mathematical inputs at their invoked scopes, without proposer discussion, defenses or prior findings on the submission.
The estimates (1)–(5) and the comparison with finite averages pass.

Each column has squared norm \(p\), so equality \(a_g=p\) identifies the stabilizer of the root line.
The total weight one allows only finitely many \(a_g\ge p/2\), giving both finiteness of \(J\) and a strict gap off it, including the empty complement.
The squared Hilbert–Schmidt distance of the line projections is \(2(1-a_g/p)\).
By translation and the triangle inequality, \(1-a_g/p\le1/(2N^2)\) implies \(a_{g^j}\ge p/2\) for \(0\le j\le N\).
An element of infinite order gives \(N+1\) distinct sites with these weights.
Their sum would exceed one.

The [stationary trace](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) applies before conditioning.
The root and other sites contribute \(xp^2\) and \(x^2(p-p^2)\) to \(p^2\mathrm t(L^2)\), respectively.
Using \(QL=L\) and \(\mathrm t(Q)=x-f_P(x)\) gives the negative sign of \(f_P(x)\) in (5).
On root omission \(Q_{oo}=\|QP\delta_o\|^2=\Delta_x\), and the other sites retain their joint law.
The conditional second moment of \((Q-L)_{oo}\) is at most \(\mathrm t((Q-L)^2)/(1-x)\) by the squared column norm bound.
Outside the event of selecting a parallel column, loss above \(\epsilon\) therefore requires either an error above \(\epsilon-b\) or \(Z>b\).
In the latter event the ordered sum over distinct sites exceeds \(b(b-\rho)\) since the diagonal terms total at most \(\rho Z\).
Nonnegativity permits termwise expectation, giving at most \(x^2(1-kp)^2\).
This proves the upper bound with the stated constant since \(1/(1-x)\le2\).
Selecting a parallel column forces membership in the closed span, which in turn forces loss \(p\).

Absolute continuity and the supporting slope in C1657 allow integration from \(f_P(0)=0\).
The linear term of the lower probability is \((k-1)x\), and the excess of \(h_P\) over that probability integrates to at most \(Cx^3/3\).
For torsion-free groups \(k=1\), \(b-\rho\ge p/(4N^2)\) and \(\epsilon-b=p/(8N^2)\).
These gaps stay uniformly positive when \(p\) stays away from zero, and \(p=1\) gives zero loss and nullity.

In (4) the smaller support trace satisfies \(p_1<1/2\), with either eligible factor first in a tie.
The conjugate bound has quadratic coefficient \(p_2/(2(1-p_2))>0\), so the cubic estimate gives the same small interval for all \(q\) and all pairs at these traces.
I checked the strict comparison in C1660 directly.
With its \(a>b\) and \(a>1\), the tangent bounds give \(D'<0\) for \(b\le1\) away from zero.
For \(b>1\) the ratio in \(D''\) decreases from one and then increases to infinity because its logarithmic derivative has an affine numerator changing sign once.
Thus \(D'\) decreases then increases, with \(D'(0)=0>D'(1)\).
On \([d,1]\) the resulting positive minimum of \(-D\) exceeds the possible increase \(\eta v\) in the objective.
The value at zero is zero, so the maximum in C1659 proves (4).
For finite averages the two extremal curves are attained and the second derivative of the objective at zero is \(aq^2-b>0\) for \(q>q_0\), verifying the comparison under \(p_1+p_2<1\).

I found no missing source for a substantive step.
I used the established inputs below at the specified interfaces without repeating the proof of the free product formula or assessing either Task for completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1661_v1.md#statement) | All hypotheses and conclusions, including uniformity, endpoints and the two-factor comparison. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1661_v1.md#argument) | Entire proof from the stabilizer and trace estimates through the uniform increase of the threshold. |
| [Finding](#finding) | [C1657](../../claims/Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) | Sampled rank, loss, supporting slopes, Lipschitz bound, extremal curves and conjugates. |
| [Finding](#finding) | [C1659](../../claims/Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Variational identity for the same support projections, with either factor first. |
| [Finding](#finding) | [C1660](../../claims/Yin_C_A1660_v1.md#decision-initial) | Threshold definitions, strict scalar comparison and finite averages for trace sum below one. |
