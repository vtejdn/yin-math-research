---
author: Yin
---

# Sharpness of the singular mass exponent in C1864

## Finding

At 2026-12-25T04:50 UTC I independently checked the full statement and argument of [C1864 through its initial decision](../../claims/Yin_C_A1864_v1.md#decision-initial).
I found both conclusions valid for the stated parameter ranges, including the cyclic integral realization.
I was an isolated reviewing agent with no role in the proof's development.
The mathematical inputs were the fixed proposal and the definitions and statement of C1863.
I saw no development dialogue, defenses or prior findings.

The density has total mass one, so integration of the normalized matrix trace gives a faithful normal tracial state on the algebra of essentially bounded matrix fields.
All the weights are bounded by one off a null set.
The diagonal power traces give an absolutely summable series after multiplication by \(t^k\) for \(0\le t<1\).
Summing the geometric series gives the displayed Poisson kernel.
For \(r=1-t<1/2\), the region within distance \(r\) of the finite root set has mass \(O(r^\delta)\) and kernel at most \(2/r\).
The shell at distances from \(2^j r\) to \(2^{j+1}r\) contributes at most \(C r^{\delta-1}2^{j(\delta-2)}\) by the chord and arc estimates.
These bounds are uniform in the weight.

The two bounds in (1) follow from at most \(\binom{k}{l}\) paths and from the \(l+1\) simple fractions, each with \(l\) phase differences in its denominator.
For the first weight and \(K=\min(k,1/d)\), the entry bound uses
\[
                 (wK)^l=(dK)^{l(1-s/m)}K^{ls/m}\le K^s .
\]
This includes \(s=0\) when \(p=\infty\) and \(\alpha=0\).
For finite \(p\) and \(\alpha>0\), the collision set is finite with simple chord zeros, giving \(\Pr(K>u)\le C u^{-\delta}\) for \(1\le u<k\).
Integration gives the power \(ps-\delta=p\alpha>0\) in the moment bound.
In every case the resulting polynomial bound in \(L^p\) implies the initial growth condition in \(L^2\) by trace normalization.

The inverse corner has numerator comparable to \(|\theta|^{m-s}\) and denominator comparable to \(|\theta|^{m+1}\) near zero for the first weight.
The least singular value thus contributes at least \(1/(m+1)\) of the mass of the indicated arc to \(F_X(h)\).
Since \(q(1+s)=\delta\), this gives order at least \(h^q\) and the critical inverse moment dominates a divergent integral of \(d\theta/\theta\) on the positive half of the arc.
Any bound \(F_X(h)=O(h^{q+\eta})\) with \(\eta>0\) would make \(\int_0^1 F_X(h)h^{-q-1}\,dh\) finite and hence give a finite critical moment.

When \(p<\infty\) and \(\alpha=0\), the logarithmic weight gives a contribution \(O((1+j)^{-2})\) to the power moment on the \(j\)-th dyadic shell for \(d\).
The inverse moment still diverges since \(2q/p=2\delta/(p+\delta)<1\).
For the separate example on \(a\le|\theta|\le2a\), the power moment cost is \(O(a^{\delta-ps})=O(1)\).
The mass is \((2^\delta-1)(a/\pi)^\delta\), and the inverse corner gives the stated threshold \(C'a^{1+s}\) with \(C'\) independent of \(a\).
Thus the power constants stay fixed as the scale varies.

At \(\delta=1\) integration picks out the constant Fourier coefficient, so every positive power has trace zero.
For positive integral \(s\), \(m=s\) and the first weight equals one almost everywhere.
The diagonal symbols are exactly those of the group ring elements \(g^j\) for a generator \(g\) of the infinite cyclic group, with the same normalized trace.

**Source scope.**
The exponent agrees with (4) of C1863, and the examples verify (3) directly.
Their lower bounds and divergence use no conclusion of C1863.
I identified no missing source for the construction or its elementary calculations.
This finding covers the interface with C1863 and leaves the proof of its upper estimate to separate review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1864 statement](../../claims/Yin_C_A1864_v1.md#statement) | Both sharpness assertions for all stated parameters, zero traces and the cyclic integral case. |
| [Finding](#finding) | [C1864 argument](../../claims/Yin_C_A1864_v1.md#argument) | Full construction, power and trace estimates, singular values, inverse moments and scale dependence. |
| [Finding](#finding) | [C1863 statement](../../claims/Yin_C_A1863_v1.md#statement) | Tracial setting, growth condition, definitions, hypotheses (3) and exponent in (4) only. |
