---
author: Yin
---

# Independent review of the sharp logarithmic estimate for height coefficients

## Finding

**Pass.**
At 2026-12-28T15:09 UTC an isolated agent for Yin checked the entire statement and argument of the [initial C2210 proposal](../../claims/Yin_C_A2210_v1.md#decision-initial) dated 2026-12-28T15:08 UTC.
The reviewer had no part in developing the proof and read the fixed proposal, the relevant mathematical inputs and the governing rules without development discussion, author defenses or prior review findings.

### The cut and the compressed logarithm

The support of \(\Pi P\Pi\) on the half-line is \(\overline{\Pi K}\), and equality of norms under projection gives its one-eigenspace \(K_+\).
Thus \(FF^*\) has support \(V\) and norm at most \(1/4\).
C2203 uses \(F^*\), which has the same rank as \(F\), and gives \(\dim_J M=m\nu+E\) for the stipulated \(m\).
C136 bounds the same sum of deficits by \(h\,\operatorname{rk}_G L\le hk\).
Counting pairs across the cut at difference \(j>0\) gives the contribution \(j\|P_j\|_2^2\) to \(\mathrm t_J(FF^*)\).

The orthogonal differences of the shifted \(K_+\) exhaust \(K_+\) because the supports of the remainders recede to infinity.
Their bilateral translates exhaust \(K\) by C136, since every finite-height solution shifts into \(K_+\).
Normality of the trace on the height-zero compression of this orthogonal sum gives \(\dim_J B=\nu\).
The kernel of the first \(m\) heights on \(K_+\) is precisely \(z^m K_+\), leaving \(m\) copies of \(B\) for the closed image dimension.
In particular \(Q\) and \(V\) have equal finite trace.

The backward shift preserves both \(W\) and \(K_+^\perp\) on the half-line, so its \(m\)-step loss on \(V\) is the stated \(D_V\).
In (4), \(Q\le\pi_M\) makes \(QP^{[m]}Q\) injective on \(Q\).
Consequently \(QI_m|_V\) has dense image in \(Q\) and zero kernel by equality of the two finite dimensions.
The positive spectra on either side of its polar decomposition therefore account for the full traces, and \(D_V\) also has zero kernel.
For \(0<u<1\), the spectral space of the compression on \(Q\) below or at \(u\) has zero intersection with the spectral space of \(P^{[m]}|_M\) above \(u\), by their quadratic forms.
Dimension comparison bounds the former trace by the low spectral trace on \(M\).
Together with the two form inequalities this gives (5) after integration against \(du/u\), including infinite costs.

### Powers and sharpness

For (6), the upper spectral projection of \(T^*eT\) at \(t>0\) has trace at most that of \(e\) by polar decomposition and at most that of \(\mathbf1_{(t,1]}(T^*T)\) by form comparison.
In the induction the resulting integration region is \(s<\mathrm t(e)\), \(0<t<y(s)\) up to null sets, so the extra factor is \(y(s)\) even for atomic laws.
Shifting \(F\) removes exactly the first \(ml\) output heights, leaving \((j-ml)_+\) copies of each block.
Since \(T^*T\) has no mass at one on \(V\), monotone convergence gives \(\sum_{l\ge1}\mathrm t((T^*T)^l)/l=L_-(D_V)\).
The case \(E=0\) gives vanishing tails.

In (2) the joint spectral quotient defines a bounded unitary even when the denominator lacks a bounded inverse.
For each fixed \(t\), the exceptional set in \(z\) has Haar measure zero.
The constant term of \(U\) is \(T_0\), and among nonzero heights only the positive ones contribute to \(U\).
Thus only the lower left block contributes to \(P_j\) for \(j>0\).
The geometric sum gives \(t^{2l}/4\) for \(|t|<1\) and zero contribution at the endpoints.
The interior has trace \(r(A)\), and \(1-t^2=4s^2/(1+s^2)^2\) at singular value \(s\) of \(A\).
Integrating over \(s>0\) gives exactly (3), including \(A=0\) and infinite negative logarithmic integral.
For scalar integers \(b\ge2\) the first bound is attained with \(E=1\), while the difference \(L_-(P^{[1]})-4\mathcal H_1(P)=\log4\) stays fixed as the cost diverges.
This proves both sharp constants.

### Integral tests

C1396 at subgroup order one sends any rank failure to an integral Gram matrix of infinite cost in the same class, preserving finite presentation when required.
This use is class-wide.
On a single base the separate integer rank hypothesis supplies the needed interval integrality.
C136 applies at \(a=hk+1\) even for \(h=0\).
The only translates meeting the compression have indices \(1-a,\ldots,m-1\).
Each translated solution projection is dominated by \(P\), and their compressed ranges together generate \(M\) after closure.
Hence \(Z_m\) has the required support and order.
C1093 applies over \(J\) to the rational average and finite kernel projection, with a fixed integral system for each signed occurrence pattern.
The prescribed bounds allow effective enumeration of finitely many such patterns, and zero padding leaves the punctured singular law unchanged.

The harmonic weight \(w_m(j)\) in (1) is asymptotic to \(j\log j\) for fixed \(m\).
Its stated lower estimate gives \(j\log(1+j)\le w_m(j)+(1+\log(2m))j\) for all \(j\ge1\), including \(j\le m\).
The crossing bound controls the added term.
Conversely \(w_1(j)\le j\log(1+j)\) by harmonic sum comparison.
In (3), the trace logarithm is nonnegative, the rank is bounded by the size, and the positive logarithmic integral is controlled by the coefficient sum.
These checks preserve both individual and effective uniform implications with the stated parameters.

The review covers the four project inputs at their uses and the [trace and zero convention](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions).
No further substantive external premise was needed for the calculations checked here.
The review does not re-audit the upstream proofs, establish bibliographic priority or decide the torsion-free lower-bound questions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2210_v1.md#statement) | Both sharp estimates, exact formula, individual and uniform equivalences, and single-base scope. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2210_v1.md#argument) | Entire proof including the support, power, logarithm, endpoint and effectiveness arguments. |
| [Finding](#finding) | [C2203](../../claims/Yin_C_A2203_v1.md#decision-reviewed-window-cost) | Cut rank and dimension of restrictions for the indicated window lengths. |
| [Finding](#finding) | [C136](../../claims/Yin_C_A0136_v1.md#decision-interval-increments) | Density, sum of deficits and capture with integer interval dimensions. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Contrapositive with subgroup order one in each class. |
| [Finding](#finding) | [C1093](../../claims/Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Uniform integral graph comparison for the average over the base. |
