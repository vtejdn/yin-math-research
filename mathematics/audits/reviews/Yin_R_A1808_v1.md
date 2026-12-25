---
author: Yin
---

# Review of the small values near a simple zero in two logarithms

## Finding

At 2026-12-25T03:11 UTC I found the full statement and argument of [C1845 v1](../../claims/Yin_C_A1845_v1.md#decision-initial) correct, including the leading constant and the Haar realization.
I reviewed the proposal dated 2026-12-25T03:10 as an isolated agent with no role in its development.
I read the fixed proposal through its initial decision and then checked the cited comparisons at their stated scope.
I received no proposer discussion, defense or earlier review of this proposal.

On the closed unit simplex \(H(x,y)/(x-\lambda y)\) extends across \(x=\lambda y\) with nonzero value by simplicity and homogeneity.
Its absolute value has positive minimum, including at the endpoints.
The second term bounds \(Z_0\) away from zero on every bounded range of \(\xi+\eta\).
Outside \(|u|\le1\) the first term forces \(\xi+\eta\ge T/a-O(1)\), even for \(D=1\).
The exponential moment bound works because \(rB-aJ=s(r-a/k)>0\).
Inside the strip, both arguments tend to infinity on the event, so the possible absence of densities on a bounded range causes no loss.

Writing \(\delta=(\lambda-1)b\), one has \(\xi+\eta=(\lambda+1)v+\delta+u\).
The Jacobian \(v^{1-D+l/k}e^{-sv/k}\) gives the density power \(p=q-D+l/k\) and rate \(J\).
At fixed \(z\), the shifts therefore contribute \(e^{-r\delta}\) to \(C_*\) and \(e^{-a\delta}\) to \(P\).
The quotient at the ray gives the stated derivative, and \(\lambda>1\) makes \(e^{-s\xi}/e^{-sv}\) negligible uniformly on the strip.
The translated event converges off a null graph since \(e^T Z_0\to B^{-l}P(z)e^{-Bw}\).
The lower bound on \(v/T\) handles negative \(p\) as well.
The allowed \(w\) are bounded below and the section length is \(O(e^{Bw/k})\), leaving exponential decay \(J-B/k=(\lambda+1)(r-a/k)>0\) against any fixed polynomial.
Integration in \(w\) yields exactly \(C_*B^{-p}J^{-1}\int (P(z)/B^l)^{-\beta}\,dz\), finite and positive.
The exponent \(p-\beta l\) agrees with (1).
Uniform comparison with \(Z\) squeezes the limiting coefficient between the factors \((1+\epsilon)^{-\beta}\) and \((1-\epsilon)^{-\beta}\) times that constant.
For example \(r=2,\ a=k=s=1,\ H(x,y)=x-\sqrt2\,y\) gives the irrational exponent \(2-1/(2+\sqrt2)\).

The coordinate characters of the torus dual to \(\mathbb Z^{2r(q+1)}\) give the independent circles and may all be fixed by the identity action.
The bound \(8r\theta\le e^{-A}\) gives the required support.
The angle transformation has positive continuous density near zero, so radial integration and the logarithmic Jacobian give the rate \(r\).
For \(q\ge2\), fixing any nonempty proper subset of small summands leaves at most \(q-2\) free large arguments with bounded tilted density.
This justifies the lower order remainder even with locally unbounded densities and gives \(c_1=c_*^q/(q-1)!\), also valid for \(q=1\).

The source comparisons are accurate at their stated scope.
C1836 concerns Lebesgue sections of semialgebraic families.
C1843 requires the weighted law of \(|\mu|/V\) on \(V>0\), so an application still needs an identification of that law or its small values.
Neither comparison supplies a proof step here.
I found no missing substantive source input and did not re-audit either comparison proof or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1845_v1.md#statement) | All hypotheses, both exponents in (1), uniform perturbations and the Haar example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1845_v1.md#argument) | Entire proof including localization, scaling, integrable domination, constant and convolution. |
| [Finding](#finding) | [C1843](../../claims/Yin_C_A1843_v1.md#decision-reviewed-tail-inversion) | Weighted small drift law as motivation. |
| [Finding](#finding) | [C1836](../../claims/Yin_C_A1836_v1.md#decision-reviewed-volume-leading-term) | Rational power in the semialgebraic volume comparison. |
