---
author: Yin
---

# Spectral medians and the limit at a fixed ratio of lengths in C2935

## Finding

At 2027-01-01T17:00 UTC an isolated agent for Yin independently checked the entire statement and argument of C2935 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the A0006 v2 contract and the indicated upstream inputs without development discussions or earlier verdicts on C2935.
The proof establishes (1)–(4) with the stated quantifiers.
The median test transfers bounds in both directions but supplies no bound for the full class in the contract.

### Coefficients and traces

In C2923 (9) the last scalar entry of the resolvent at degree \(q\) is \(r^{-1}(uA(r))^q\).
Comparing at infinity cancels exactly one power of \(r^{-1}\) against the resolvent expansion.
Left multiplication by \(u^{-q}\) puts the factors at \(1-q,\ldots,0\).
The support projection of \(H\) fixes each column \(b_i\) in its copy, and on its range \(\delta I\le C_{i-1}\le mI\) for \(\delta=m-r_0\).
This gives the norm expansion down to every \(r>r_0\) in C2932 (5)–(6), with \(a_1=I\) and positivity from the separate copies.
The convention in C2932 enlarging a trivial base is immaterial here, since in that case all the site coefficients are scalars and the same tensor identities hold with point masses.
The upper right block of the augmented power is \(\sum_{j=0}^n T^je\,m^{n-j}\).
Degree \(q\) removes all terms with \(j<q\), and \(P_{q,q}=I\) gives the lower bound in (5) for this integral element.

For \(w=r-m>0\), the logarithm of the product \(rA(r)\) sums the separate logarithms.
I also checked the positive real specialization of the determinant calculation in C2923 and C2922 (7) directly.
With \(F=w+C_{i-1}\) and \(d=b_i^*F^{-1}b_i\) in the original group, the derivative of \(\mathrm t\log(F+s b_i b_i^*)\) is \(\tau(d(I+sd)^{-1})\), since \((F+s b_i b_i^*)^{-1}b_i=F^{-1}b_i(I+sd)^{-1}\).
Integration from zero to one gives \(\tau\log g_i(w)\) with the scalar probability trace.
Summing telescopes between \(H^2\) and \(H^2+H\) after adding \(wI\) to both.
Thus \(\Phi\) uses the summed law of \(H\).
By monotone convergence its limit is \(\mathrm t\log(I+H)-2\mathcal P_G(B)\), with no contribution from any atom at zero.

### Uniform estimate and quantiles

The conjugations in (6) cancel on each site.
The trace factors for individual tensor summands even when the different lengths at one site do not commute.
For the spectral comparison, the right support of \((I-Q)V\) has trace at most \(\tau(I-Q)\) by polar decomposition.
On the intersection in the proof, \(V\) maps into \(Q\), giving the asserted lower form bound and the stated loss by the dimension inequality for projections.

The successive probability bound for positive lengths follows by applying \(m-C_{i-1}\le mI\) to its own powers before compression.
Summing after shifting the index by \(l-1\) gives \(\Pr(J_i\ge l)\le e^{-(l-1)y}\).
In (7) one may take \(M_k=2k(1+Y_k)^2\), since \(y/(1-e^{-y})\le1+y\) and the site factors are independent.
The mean excess at \(Y_k\) is at most \((16k+1)/(256k)\), so (8) crosses every indicated level.
Its solution gives mean total length \(n-z\sqrt q/y\), with probability loss at most \(M_k/z^2\) on the stated interval.

In (9) the weight of \(P_{l,q}\) simplifies to \(m^{q-l}\).
The comparison variable has shift \((t-1)y\) because \(V^2=A(r)^{\otimes q}\) and \(r=me^y\).
Clipping the upper near-minimizer costs at most \(1/\sqrt q\) in the linear term, and both choices satisfy \(1/y\le t\sqrt q\le n\).
For example, put \(h=\log(2n)\) and take threshold \((k+4)zh/\sqrt q\) in (10).
Each of the upper centering error \(2/\sqrt q\) and lower comparison loss \(2z/\sqrt q+(\log 2)/q\) is at most \(2zh/\sqrt q\) since \(n\ge2\).
The two variance bounds for the comparison variables and the projection loss therefore give a total probability bound \((2+2M_k)/z^2\).
The deterministic bounds in the proof cap the deviation by \((k+4)h\), covering also \(q=1\).
Integrating yields (2) with, for instance, \(C_k=(k+4)(3+2M_k)\).

For fixed input and fixed \(m\), splitting the infimum at any \(a>0\) proves the stated increasing limit even when \(\log E=\infty\).
An interior quantile of order \(v\) has at least \(\min(v,1-v)\) of the mass at distance at least its deviation from \(\Xi(q)\), also for atoms or a gap of medians.
This proves (3) without interchanging the endpoint limit with a family supremum.
At \(q=1\) the normalized value is zero.
The bound on \(\mathrm t\log(I+H)\) gives both transfer constants, and a torsion element must project trivially first to the shift and then to every base coordinate for torsion-free \(G\).

### Unaugmented coefficient

Local norm differentiation is justified by a smaller radius in the convergence interval and \(A(r)\ge I/r\).
Cyclicity gives the trace derivatives in the proof, and faithfulness applied to the positive sum for \(\psi''\) forces \(D=I\) if it vanishes, contradicting \(E_2\ne0\).
Thus the mean decreases strictly to one.
The infimum is finite by \(\psi(x)\ge-x\), \(x_0\ge0\) and testing any fixed \(x>x_0\).
Testing a fixed near-minimizer gives the upper bound in probability along every sequence with \(n/q\to t\).

At an interior mean the common part \(dK\) exists since \(E_1\) is bounded below and \(E_2\) has positive mass away from zero.
The replacement preserves the scalar mean, and the exponential tail at fixed \(x\) gives finite variance.
On the retained lists \(l\) is bounded below by a positive multiple of \(q\).
The required number of twos is the integer \(n\) minus the unchanged lengths and \(l\).
It differs from \(l/2\) by \(o(q)\) uniformly, so adjacent binomial probabilities along the path from the center have ratios at least \(1/2\) eventually.
The equal operator halves give exactly the same binomial fractions, proving the subexponential lower bound before conjugation in (6).

For (11), the first nonzero \(Qb_i\) in C2932 (8) makes \(Q\) reduce \(C_{i-1}\), giving a single nonzero lower operator for all \(j\ge2\) after scaling.
The joined projection has trace \(1-(1-\tau K')^l\).
At \(t=1\) the excess is sublinear, including sequences alternating with \(n=q\).
For finite \(\lambda_*\) the bounded derivative ensures a finite boundary value of \(\psi\).
Keeping \(1<t'<\lambda_*\) fixed makes the reserved excess positive and asymptotic to \((t-t')q\), even at \(t=\lambda_*\).
The two high spectral projections on separate factors have product trace tending to one.
Taking the limits in the stated order gives the boundary infimum.
This proves trace probability convergence, with no control of a logarithmic integral over exceptional spectra.

### Source scope

The cited fixed passages supply the required coefficient and trace identities.
I found no missing substantive source for the new reasoning.
The review checks the upstream uses specified below and makes no wider assessment of their proofs, external source proofs or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2935 statement](../../claims/Yin_C_A2935_v1.md#statement) | Both coefficients, uniform estimate, all indicated quantiles, transfer and fixed-ratio limit. |
| [Finding](#finding) | [C2935 argument](../../claims/Yin_C_A2935_v1.md#argument) | Whole proof including (5)–(11), constants, kernels and both endpoint arguments. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Original normalization and scope of the reduction only. |
| [Finding](#finding) | [C2932 notation](../../claims/Yin_C_A2932_v1.md#two-functions-of-the-moment-order) | Support inverses and radius in (1). |
| [Finding](#finding) | [C2932 coefficients](../../claims/Yin_C_A2932_v1.md#positive-coefficients-at-a-fixed-shift-degree) | Expansion, site order and concatenation in (5)–(6). |
| [Finding](#finding) | [C2932 lower bound](../../claims/Yin_C_A2932_v1.md#the-moment-exponent-of-the-active-part) | Common lower operator in (8). |
| [Finding](#finding) | [C2923 matrix](../../claims/Yin_C_A2923_v1.md#two-choices-of-sites) | Independent placement of complete pairs and matrix dimensions. |
| [Finding](#finding) | [C2923 product](../../claims/Yin_C_A2923_v1.md#moment-comparisons) | Positive real product and determinant calculation following (8). |
| [Finding](#finding) | [C2923 resolvent](../../claims/Yin_C_A2923_v1.md#separating-powers-by-shift-degree) | Degree and power normalization in (9). |
| [Finding](#finding) | [C2922 conventions](../../claims/Yin_C_A2922_v1.md#original-input-and-threshold) | Summed law, shift, increments and omitted logarithm. |
| [Finding](#finding) | [C2922 increments](../../claims/Yin_C_A2922_v1.md#telescoping-the-positive-increments) | Positive real specialization of (7) and limit at zero. |
