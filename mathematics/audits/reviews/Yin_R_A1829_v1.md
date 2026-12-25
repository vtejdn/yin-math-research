---
author: Yin
---

# Review of logarithmic tails under stretched exponential power bounds

## Finding

At 2026-12-25T04:58 UTC I independently checked the full statement and argument of [C1866 v1 through its initial decision](../../claims/Yin_C_A1866_v1.md#decision-initial) dated 2026-12-25T04:57 UTC.
I had no part in developing the proof.
In an isolated context I read the fixed submission and its cited mathematical inputs, then checked the applicable findings on those inputs.
I saw no proposer discussion, defense or earlier review of this submission.
The proof establishes both estimates in (1), uniform integrability at every fixed order below \(q\), and both sharpness assertions.

### Radial comparison and moments

The scalar inequality \(2\log^+s\le\log(1+s^2)\) and concavity for the normalized spectral law give \(\tau\log^+|X^n|=O(1+n^\beta)=o(n)\).
Thus C1865 supplies \(J\ge0\), essential for using the one-sided hypothesis on \(J\).
Its derivative formula gives an integrable derivative of \(f(t)-\tfrac12\log t\) near one since \(\delta>0\).
The boundary equality in (2) therefore gives a finite logarithm, so the kernel has trace zero and vanishes by faithfulness.
Integrating over \([r^2,1]\) gives \(b_r=O((1-r)^\delta)\) for \(r\ge1/2\).
When the positive power traces vanish, \(J=1\) and (2) gives logarithm zero.

The maximum of \(2Cx^\beta-\epsilon x\) occurs at \(x=(2C\beta/\epsilon)^{1/(1-\beta)}\) and is a positive constant times \(\epsilon^{-b}\).
The remaining geometric sum and \(a_r^2\) each cost \(O(\epsilon^{-1})\), including the \(n=0\) term since \(C\ge1\).
This verifies square summability before applying C1865 (3).
With the specified \(\epsilon\), the exponential factor is \(e^{T/2}\) and \(h^2=e^{-2T}\).
The change \(u=e^{-s}\) gives the claimed integrated estimate with \(\delta/b=q-1\), uniformly also on bounded \(T\)-intervals by fixing \(r\).
Monotonicity gives \((T/2)F(e^{-T})\le\int_{T/2}^T F(e^{-s})\,ds\), and \(F\le1\) handles \(1\le T<2\).
For \(L=(-\log|I-X|)_+\) and \(0<p<q\), the trace of \(L^p1_{[T,\infty)}(L)\) is bounded by
\[
 T^p F(e^{-T})+\int_T^\infty p s^{p-1}F(e^{-s})\,ds=O_p(T^{p-q}).
\]
This tends uniformly to zero and includes any atom at \(T\).

### Sharpness

The matrix sizes partition the angle space measurably, and integrating the normalized traces against the probability density gives a faithful normal tracial state on the bounded fields modulo null sets.
The normalized trace of the \(n\)-th power in each fiber is \(e^{inx}\) regardless of size.
In the estimate from C1864 the equation \(e^{ix}=1\) has only the solution \(x=0\) on the chosen angle interval, with mass \(O(v^\delta)\) within distance \(v\).
For \(t>1/2\) the shells starting at \(1-t\) contribute \(O((1-t)^{\delta-1}2^{j(\delta-2)})\) for \(j\ge0\), so no dimension factor enters.
For \(t\le1/2\) the kernel is bounded, and for \(\delta=1\) the angle law is uniform.

For \(y\le1\) the bound uses \(nu\le n^\beta\).
For \(y>1\), \(m-1\le u^{-b}=n^\beta y^{-b}<nu\) keeps the binomial indices in the increasing range of \(j\log(2enu/j)\).
The function \(y^{-b}\log(2e y^{1+b})\) is bounded there since \(b>0\), and \(\log(n+1)=O_\beta(n^\beta)\).
Together with the scalar fibers this gives uniform operator norm growth.
For \(0<u\le c_0T^{-1/b}\) the inverse entry has logarithm at least \((c_0^{-b}T-1)\log 2\), exceeding \(T\) for small fixed \(c_0\) and large \(T\).
The normalized mass from one singular value is at least \(u^b/2\).
Integrating \(u^{b+\delta-1}\) up to \(c_0T^{-1/b}\) gives order \(T^{-q}\) for the same operator at every large \(T\), forcing divergence at order \(q\).

For the integer shifts each product of \(n<m\) consecutive weights contains at most \(1+n/l\) doubled entries, with \(n/l\le n^\beta\).
Strict triangularity gives zero positive power traces and nilpotence.
The corner of the inverse contains exactly \(\lfloor(m-1)/l\rfloor\sim m^\beta\) doubled factors.
Hence \(0<c_1<\log 2\) works eventually, with normalized mass at least \(1/m=c_1^{1/\beta}T^{-1/\beta}\) at \(T=c_1m^\beta\).
This conclusion concerns a sequence of sizes.

### Sources and limits

I checked C1865 against [R1828](Yin_R_A1828_v1.md#finding) for the radial and integrated estimates and C1864 against [R1827](Yin_R_A1827_v1.md#finding) for the phase estimate.
I found no missing source input in C1866.
I used the earlier coverage of the underlying operator theory without re-auditing its original sources.
This finding concerns C1866 alone and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1866_v1.md#statement) | All parameters, injectivity, boundary logarithm, uniform tails and moments, zero traces and both sharpness assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1866_v1.md#argument) | Whole proof including the radius choice, varying matrix sizes, single-operator endpoint and spaced integer weights. |
| [Finding](#finding) | [C1865](../../claims/Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Hypothesis (1), positivity of J, (2), its derivative, radial cost and integrated (3) with the square sum. |
| [Finding](#finding) | [C1864](../../claims/Yin_C_A1864_v1.md#decision-reviewed-critical-power-exponents) | Angle density and Poisson kernel estimate in Diagonal phases restricted to the single first phase. |
