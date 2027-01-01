---
author: Yin
---

# Independent review of the finite-power moment tests in C2923 v1

## Finding

At 2027-01-01T14:52 UTC I independently checked the full statement and argument of C2923 v1 for Yin.
I was an isolated agent outside proof development.
I received the fixed claim, the A0006 v2 contract and the mathematical inputs below, without development dialogue, assessments or prior reviews.
I find the assertions proved at their stated scope.

### The two matrices and moment estimates

Write \(d=k^2+1\) and use the sum trace on matrices and probability trace on a single group algebra.
Embedding each whole pair \((C_{i-1},b_i)\) in its own factor preserves its law and the Schur complement \(g_i\).
In particular \(\ell(g_i(w))=\ell_G(w+C_i)-\ell_G(w+C_{i-1})\) for the original operators on the right, since \(w=z-m\) misses \([-K,0]\).
These numbers telescope even though the successive operators belong to different copies.
The last pivot is \(z-u a(w)\) with \(a=g_k\cdots g_1\) at one site.
C2922 (6)–(8) therefore give the same exterior potential in both cases and the same radius after taking the maximum with \(m\).
Both constructions are integral.
When \(G\) is torsion-free, an element of finite order projects trivially first to the shift quotient and then to every component of the base group.

In (6) the intersection of the low right subspaces has codimension in trace at most the sum of the upper tails.
Integration gives precisely the costs \(a_j^{-p}\), and norm convergence permits passage to the limit by continuity of \(|X|^p\) on bounded sets.
Padding preserves positive moments, so multiplication by contractions and compression are valid with the same constants.
For the product inequality, C0927 (3) applies to every scaled bounded factor.
For \(s\ge0\), integrating \(\log^+(s/t^{1/k})\) against \(p^2t^{p-1}\,dt\) gives \(s^{kp}/k\).
The case \(k=1\) gives the left side after integration, and normalization of the factors gives the desired bound.
In (7) the polar part of the column leaves a contraction between two copies of \(g_i(x)^{1/2}\), since \(|z-(m-t)|\ge x+t\) for \(0\le t\le m\).
This gives (8) by the product bound, or by tensor independence with equality on the positive ray in the independent construction.

### Recovering the exponential rates

Solving for the last column of \(R\) starts with \(1/z\) and gives \(fRe=a/z\).
Each insertion of \(euf\) increases degree by one, so expansion at infinity gives (9), including the scalar corner \(1/z\) in degree zero.
Each fixed degree extends holomorphically to the exterior by its finite resolvent formula.
A product of \(q\) shifted copies has moment \(\|a\|_p^{pq}\) because the operators and their adjoints commute across distinct sites and their traces factor.
This proves (10) and the uniform moment bound (11) under the circle hypothesis.
The diagonal inverse bound \(1/x\), finite triangular expansion and \(\|g_i(w)\|\le1+b^2/x\) give the computable bound (12).

Sampling at \(N>n\) leaves only indices \(n+jN\) with \(j\ge0\).
The inner-circle coefficient estimate gives (13) even after dropping the extra factor \((r'/r)^{n+1}\).
With \(N=(n+2)^3\) and (14), the logarithmic loss is at most \((n+1)(\log A+h\log(1+2n))\), dominated by \(n^2/(2(m+1))\) with computable slack.
The denominator tends to one, and fixed circles give still faster decay.
Equal weights in (6) cancel the \(N^{-p}\) on each summand of the average.
The resulting loss \(N\), the error cost \(2^p\) and the degree cost \((n+1)^{1+p}\) yield (15) also below order one.

Conversely, twists preserve trace and recover each degree exactly at order \(n+1\).
For \(r_p(T)<r_0<r\) and \(r>m\), the weighted series estimate is \(O((q+1)(r_0/r)^{qp})\) by setting \(n=q+j\) and using \((j+1)^{2p}(q+j+1)\le(q+1)(j+1)^{2p+1}\) against the geometric decay in \(j\).
Thus (10) forces strict inequality \(\|a(z-m)\|_p<r\).
Continuity and monotonicity of the positive-ray factors, with limit one at infinity, give the unique crossing when \(\Lambda_p(0+)>m\).
Equality at the endpoint needs only the upper bound at every \(r>m\).
This proves (4) and the stated one-sided bound for the original sites.

### Decreasing orders and quantifiers

At fixed \(r>\max(m,\rho(T))\) the bounded logarithms give \(\log\Lambda_{kp}(r-m)\to\Phi(r-m)<\log r\).
One small fixed order suffices before comparing with \(q_n\), since \(d^{(1/q_n-1/p)/n}\to1\).
C1505 applies to bounded \(T\) with trace divided by \(d\).
Restoring mass \(d\), each open radial tail above \(0<r'<\rho(T)\) has positive limiting lower bound, even if the boundary has mass.
This gives (3) and, when \(m<r'<\rho(T)\), the lower estimate \(L_n\ge c_0(r'/m)^{np_n}\) for all large \(n\).

The bound \(kp_n\log g_i(1/n)\le kc_b\) gives the circle hypothesis under (2) by scalar integration and C2922 (7).
In (15), \((n+1)^{p_n}\le e\), \(L(1/n)^{p_n}\le A e^h\), \(r^{p_n}\le m+1\) and \((r/m)^{np_n}\le e^{1/m}\).
The remaining growth is at most quartic, and the finitely many early terms admit a common bound by expanding \(T\).
A lower bound \(-C\) gives a sufficient common threshold
\[
 \log m\ge e^{kc_b}\big(k\log(1+b^2)+2C\big),\qquad m\ge K.
\]
Conversely a common \(m\) with polynomial control gives \(\mathcal P_G(B)\ge-\tfrac12\log m\) memberwise.
These implications preserve the individual, fixed-group, bounded-complexity and fixed-template quantifiers, including torsion-free inputs.
The sufficient and necessary thresholds can differ.
The zero input has omitted logarithm zero.

### Negative moments and the example

Row permutations preserve \(H\) and expose each diagonal of \(F(x)\) as the first factor.
If every ordering has \(\Lambda_p(0+)\le m\), each diagonal has moment at most \(m^p\), so the pinching estimate gives \(\mathrm t F(x)^p\le k^{p+1}m^p\).
Conversely a uniform trace bound \(D\) gives \(\Lambda_p(0+)\le D^{k/p}\) by compression and inverse order.
These comparisons use spectral tails for positive operators and hold for all \(p>0\).
Polar decomposition gives the stated scalar integrand, which stays one on the kernel and increases to \((1+t^{-2})^p\) off zero.
This proves the uniform equivalence with (5).

C1849 (1) at \(a=0\) gives injectivity, zero logarithm and tail asymptotic \(\pi^2/(24s^2)\) at \(e^{-s}\).
Multiplication of that tail by \(e^{2ps}\) gives a divergent lower bound for every negative moment in (5).
Here \(k=1\), the sites coincide and \(E(B)\le1+b^2\le K\).
The example excludes necessity of fixed positive order and leaves the original lower-bound questions open.

### Source scope

The cited fixed mathematical inputs supply the required statements with the indicated normalizations.
The product estimate is the noncommutative Hölder inequality derived here from the positive logarithm inequality attributed in C0927 (3) to FK86, Theorem 4.2 (iii), p. 286.
I checked the local derivation and the cited claim interfaces, without reauditing the upstream proofs or independently inspecting original publications.
I found no missing mathematical premise in C2923.
This review makes no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2923 v1 statement](../../claims/Yin_C_A2923_v1.md#statement) | Both site choices, all moment and radius assertions, quantitative transfers, row orders and example. |
| [Finding](#finding) | [C2923 v1 argument](../../claims/Yin_C_A2923_v1.md#argument) | Whole proof, including (6)–(15), moving circles, endpoint bounds, arbitrary kernels and counterexample. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zeros, group classes and quantifiers for the reductions. |
| [Finding](#finding) | [C2922 v1 statement](../../claims/Yin_C_A2922_v1.md#statement) | Equations (1)–(4), crossing and uniform thresholds. |
| [Finding](#finding) | [C2922 v1 argument](../../claims/Yin_C_A2922_v1.md#argument) | One-site law, telescoping, exterior potential (6)–(8) and transfer of bounds. |
| [Finding](#finding) | [C1311 v1 comparisons](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) | Sum tails and bounded factors in the sum trace. |
| [Finding](#finding) | [C0927 v1 positive logarithms](../../claims/Yin_C_A0927_v1.md#what-a-single-power-sequence-can-force) | Inequality (3) for bounded scalar factors in finite trace. |
| [Finding](#finding) | [C1505 v1 statement](../../claims/Yin_C_A1505_v1.md#statement) | Weak radial convergence for normalized matrix trace. |
| [Finding](#finding) | [C1849 v1 statement](../../claims/Yin_C_A1849_v1.md#statement) | Injectivity, logarithm and the second estimate of (1) at zero drift. |
