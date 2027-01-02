---
author: Yin
---
# The identity coefficient and the transition in the available length

## Finding

At 2027-01-02T03:42 UTC an isolated agent who had no part in developing the proof independently checked the entire statement and argument of C3015 v1 for Yin.
The initial inputs were the fixed claim, the A0006 v2 contract and the mathematical inputs specified below.
No development discussion, assessment, author defense or earlier review was consulted.
I find the argument valid for all the stated lengths and all four tests, with the upstream results taken as given at the indicated interfaces.

### Coefficients and conditioning

In C3012 (4)–(5) the compulsory steps leave exactly \(N\) degrees for \(n=N+q\).
The active augmented entry in C3013 is \(h^2+j-1\) at row step \(j\), regardless of the ordering.
The resulting scalar factors telescope to \(A\) at each of the \(p=q-1\) other sites and to \(B_1\) for steps \(2,\ldots,h\) at the observed site.
The surviving first factor gives the diagonal of \(D(mI-D^2)^{l-1}\) at degree \(l>0\).
Summing the same identity functional over the \(h\) row choices gives the summed trace and constant \(h\).
Unused degrees contribute \((1-mt)^{-1}\), proving (2).
The group-ring calculation gives integers, and positivity of the spectral polynomials and the scalar coefficients gives \(M\ge hL\ge hm^N\).

Indeed \(A(t/m)=1+(h/m)t/(1-(1-h^2/m)t)\), with value \((h+1)/h\) at \(t=1\).
This yields the stated mixture and mean \(\mu\), and \(B_1(t/m)\) has the analogous tail with numerator coefficient \((h-1)/m>0\) and ratio \(1-(h^2+1)/m\).
After removing \(m^N\) and the two generating-function normalizations, the denominator is \(\Pr(S\le N)>0\).
At residual length \(j\) the positive degrees sum to \((x/m)\sum_{a=0}^{j-1}(1-x^2/m)^a\), exactly \(f_j(x)\) including the empty sum and \(x=0\).
In particular \(R_{0,q}=h\).

### Local probabilities and the three ranges

For \(y\in[y_0,1]\) the masses at zero and one have computable positive lower bounds from the original masses and \(y_0\).
The geometric tails bound the second moments uniformly.
In the fair-bit decomposition the provisional sum is a conditional expectation, so its variance is bounded by that of \(S\).
The exceptional count probability is at most \(4(1-d)/(dp)\).
Together with the bounded shift \(\mathbb E_yY\), these estimates give the joint event of probability at least \(1/2\) used in (7).
On this event the required number of heads is integral and within \((C_2+3)\sqrt{2l/d}\) of \(l/2\).
For large \(l\) this window lies in the support.
The displayed successive-ratio bound gives a constant lower fraction of the maximum throughout the window by multiplication over \(O(\sqrt l)\) steps.
The variance bound on the central mass and summation over the central window then bound the maximum on both sides by multiples of \(l^{-1/2}\).
For the upper bound only the count restriction is needed, since its exceptional probability is \(O(p^{-1})\).

For \(N\ge p\mu\) the indicated interval below the mean contains at least \(\sqrt p/2\) integers for large \(p\).
Its unconditional mass bounds the conditioning probability below and gives residual at least \(N-p\mu+\sqrt p\).
The absolute first moment about \(p\mu\) costs \(O(\sqrt p)\) before conditioning.

For \(p\mu/2\le N<p\mu\), the derivative of \(\mu_y\) with respect to \(\log y\) is the variance of \(X_1\) under the tilt.
It lies between positive constants by the moment bounds and \(\operatorname{Var}_y X_1\ge\Pr_y(X_1=0)\Pr_y(X_1=1)\).
Thus \(t=-\log y\asymp\mu-N/p\), giving the claimed scale \(1+L\).
Undoing the tilt at \(N-j\) produces \(y^j=e^{-tj}\) after cancellation.
For \(0\le j\le L\) this factor is at least \(e^{-1}\), and (7) gives denominator at least a constant times \((1+L)/\sqrt p\).
When \(L=\sqrt p\) the denominator is at most one and the first moment numerator is \(O(\sqrt p)\).
Otherwise the geometric sums bound them by \(O((1+L)/\sqrt p)\) and \(O((1+L)^2/\sqrt p)\), respectively.
For \(L\ge4\) the last half of the interval carries a fixed fraction of the denominator.

For \(N<p\mu/2\) I checked the coefficient recurrence by multiplying the derivative by \((1-\alpha t)(1-\beta t)\).
At \(b_0=1\) the left side of the strict choice is \((\beta-\alpha)/2\).
A rational \(b_0>1\) therefore leaves a fixed positive margin times \(p\) against the constant \(b_0\) in the induction.
Convolution preserves the successive lower bound up to \(N\) because the new endpoint term is nonnegative.
Shifting the entire lower tail gives \(\Pr(J_0\ge j)\le b_0^{-j}\), and \(s\le1+2/\mu\).
For bounded \(p\), the uniform positive mass at \(S=0\) suffices even as \(N\) grows.
All thresholds are effective from the rational generating functions, a positive lower bound for the tilt solving \(\mu_{y_0}=\mu/2\), and the elementary inequalities above.

### Spectral and uniform conclusions

The increments of \(f_j\) are nonnegative and decreasing.
Concavity and (6) give the upper comparison, while on \(J_0\ge cs\) the lower multiplier is at least \(\min(1,c)Z_s\).
The constant \(h\) covers bounded \(s\) by the stated norm bound.
At \(B=0\), \(u^*u\ge hI\) bounds the nonzero spectrum away from zero and gives \(h\le M(0;m)/L\le h+1\).
For a fixed positive deficit per site the bound \(s\le1+1/\epsilon\) is uniform at fixed \(h,m,\epsilon\).

In table order the scales are comparable to \(q^2,q,\sqrt q,q^{1-\theta}\).
The two positive excesses eventually have orders \(q^2,q\), the critical floor loses less than one, and the final deficit is eventually in \([p^\theta,p^\theta+1)\).
The finite initial range can use \(1\le s\le1+\sqrt p+N\).
The geometric multiplier bounds about the first crossing give a weighted sum comparable to \(1+\log(m/x^2)\) for \(x>0\) at fixed parameters.
Each multiplier vanishes at zero and the weighted constant term has finite positive sum.
Nonnegative integration therefore compares the full series \(T\) to
\[
 U=h+(h-\dim_{\mathrm t}\ker X_B)(1+\log m)-4\mathcal P_J(X_B).
\]
The factor four uses \(D=X_BX_B^*\) and the unnormalized trace.
Writing \(cU\le T\le CU\) and \(H=h\log(1+3\sqrt h)\), the C3013 transfer gives
\[
 T\le K\ \Longrightarrow\ \mathcal P_G(B)\ge -K/(4c)-H,\qquad
 \mathcal P_G(B)\ge-F\ \Longrightarrow\ T\le C[h+h(1+\log m)+4(F+H)].
\]
These estimates preserve the fixed budget, group or template restrictions, including torsion-free inputs.
They require no uniform tail convergence and give no unconditional bound for the families in A0006 v2.

### Sources and limits

The cited fixed inputs supply the required formulas and comparisons.
C3014 supplies the pairing comparison motivating the question, and C2935 supplies the neighboring-length idea.
C3015 proves the sharper local probability bounds directly.
I found no missing substantive external input in this argument.
This review covers applicability of the upstream results without reauditing their proofs or external sources and makes no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3015 v1 statement](../../claims/Yin_C_A3015_v1.md#statement) | All lengths, both comparisons, four series tests, uniform transfers and the fixed deficit bound. |
| [Finding](#finding) | [C3015 v1 argument](../../claims/Yin_C_A3015_v1.md#argument) | Entire proof including the coefficient extraction, conditioning, effective local bounds, transition ranges and spectral integration. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero and the individual and uniform quantifiers. |
| [Finding](#finding) | [C3012 v1 coefficients](../../claims/Yin_C_A3012_v1.md#coefficients-and-their-norms) | Power, shift, retained copy and trace conventions. |
| [Finding](#finding) | [C3012 v1 expansion](../../claims/Yin_C_A3012_v1.md#positive-coefficients-after-forgetting-some-factors) | Equations (4)–(5) with the C3013 matrix and its first diagonal factor. |
| [Finding](#finding) | [C3012 v1 binomial bound](../../claims/Yin_C_A3012_v1.md#argument) | In the norm comparison at length \(q^2\), the lower bound on \(1-(1-y)^{q-1}\) with \(q-1\) replaced by \(j\ge1\). |
| [Finding](#finding) | [C3012 v1 summation](../../claims/Yin_C_A3012_v1.md#summing-the-scales) | Omitted-zero logarithmic integral and uniform transfers. |
| [Finding](#finding) | [C3013 v1 input](../../claims/Yin_C_A3013_v1.md#a-single-central-variable) | Single column, exponents, group and coefficient budget. |
| [Finding](#finding) | [C3013 v1 comparison](../../claims/Yin_C_A3013_v1.md#retaining-the-criterion) | Augmented active entries, norm and logarithm comparison. |
| [Finding](#finding) | [C3014 v1 pairing](../../claims/Yin_C_A3014_v1.md#what-changes-under-pairing) | Motivating comparison only. |
| [Finding](#finding) | [C2935 v1 neighboring lengths](../../claims/Yin_C_A2935_v1.md#locating-a-single-unaugmented-coefficient) | Precedent for splitting two adjacent masses only. |
