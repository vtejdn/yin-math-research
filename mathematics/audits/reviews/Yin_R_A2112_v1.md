---
author: Yin
---

# Resolvents, spectra and truncated logarithms on random graphical quotients

## Finding

At 2026-12-27T21:31 UTC I completed the mathematical check for Yin as an independent agent outside proof development.
I reviewed the entire statement and argument of [C2143 v1, initial decision of 2026-12-27T21:29 UTC](../../claims/Yin_C_A2143_v1.md#decision-initial), including its direct inputs.
I formed my findings from the fixed mathematics, source evidence and [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) in isolation from development discussions, drafts and prior judgments on this claim.
I then checked the selected decisions and review coverage of the inputs.
The argument proves all the stated conclusions.
The comparison at finite logarithmic depths leaves the individual infinite tail in A0006 open.

### The common event and the resolvent

For one scalar entry, fix the source column and use the tree with edges given by left multiplication.
For a nonempty reduced suffix \(v\), the translated equation for \(x\mapsto Y(xv)\) has its source at \(v^{-1}\).
On the branch containing that source all the corresponding monoid entries vanish because the concatenation cancels.
On every other branch \(U\), for nonreal \(z\), the possible restrictions lie in the range of
\[
  (zI-X_{UU})^{-1}X_{U,U^c}
\]
followed by selection of the output coordinate.
The inverse exists by selfadjointness of the compression, and every contributing point in \(U^c\) lies in \(B_R\) since the path crosses the identity.
This gives at most \(b|B_R|\) dimensions per branch in the cut argument of C2138.
The empty row and empty column add at most two, and nonreduced indices add none.
Every minor of size \(m+1\) thus vanishes, also at real resolvent points by continuity from above.

The weighted \(\ell^2\) norm in (4) of the \(j\)-th summand in the inverse expansion is at most
\[
  \frac{\sqrt b}{1+|z|} e^{2\rho R}
      \big[e^{4\rho R}(1-\delta^2/9)\big]^j .
\]
Indeed the lower singular bound divided by \(1+|z|\) is at least \(\delta/3\), using \(|z|-1\) when \(|z|>2\), and the propagation radius is at most \((2j+1)R\).
For \(4\rho R\le\delta^2/18\) the ratio is at most \(e^{-\delta^2/18}\), giving (4).
Multiplication by \(e^{2\rho |w|}\) uses monoid length, so it scales rows and columns separately even at the zero entries.
With \(2a<\kappa\) and \(4a<c_1\), (4) applies eventually and C2142 (2) leaves weight \(e^{\rho |w|}\) on the nonidentity fiber terms with total at most \(C e^{-(c_1-2a)L}\).
The common event there covers every entry, matrix and parameter at this fixed rank bound.
For each fixed sample the tail beyond length \(N\) has the extra factor \(e^{-\rho N}\) after removing this weight.

This proves normal convergence on \(\Omega\).
Beyond the sum of the coefficient norms the absolutely convergent Neumann series identifies the fiber sum with the quotient trace matrix.
Vertical motion away from the real axis increases distance to the free spectrum, giving the required connectedness separately above and below.
On a real interval in \(\Omega\), pairing inverse words gives a selfadjoint boundary value.
Thus the negative imaginary part of the summed quotient trace tends uniformly to zero on compact subintervals.
Integrating the positive resolvent kernel on such a subinterval gives limit \(\pi\) at each interior spectral variable, so Fatou's lemma excludes mass there.
Faithfulness excludes spectrum on the open real part of \(\Omega\).
The trace identity now holds there by continuity, and removing the identity coefficient gives (1) after decreasing \(c<a\).

### Recovering the other spectral inclusion

The two spectra lie in \([-2,2]\), so subtracting the constant and using the stated extension gives a test bounded by two with unchanged Lipschitz bound.
Integrating \(\min(|t|,4)\) against the Poisson kernel at \(2\delta\) costs \(O(\delta(1+|\log\delta|))\).
Taking the operator imaginary part commutes with compression to the identity sites, hence the matrix estimate also covers off-diagonal entries.
The integral of the resolvent error over the bounded test support gives \(O(e^{-(c_1-2a)L})\), proving (2) uniformly.

For any free spectral point \(\lambda\), \(q(\lambda)=1\) and \(0\le q\le1\) on the common interval.
Haagerup's bound, summed by Cauchy–Schwarz through degree \(2kR\) and then over the fixed matrix entries, costs \(O((1+k)^{3/2})\) times the square root of the unnormalized trace of \(q(X)^2\).
Consequently the free trace is at least \(c'(1+k)^{-3}\).
The quotient trace is at most \(b e^{-kh^2/8}\), since \(|x-\lambda|\ge h\) there.
Extending \(q^2\) constantly beyond each endpoint gives a global \(O(k)\)-Lipschitz test.
With the indicated \(k\), the error relative to the free lower bound is \(O(k^4e^{-c_2L})=o(1)\).
This forces \(h^2=O(\log(2k)/k)\) uniformly, as required.

### Singular laws and the depth range

The selfadjoint dilation has free norm \(\|A\|\) and the same radius bound.
Its absolute value has the asserted input and output blocks.
For a square input the nonzero spectra coincide by polar decomposition and the kernel traces coincide by equality of the support traces.
Faithfulness therefore gives the same zero eigenvalue criterion, and zero as a limit of nonzero points is common as well.
Taking absolute values is Lipschitz on the real axis and contracts Hausdorff distance.
Intersecting the events for the two fixed sizes preserves probability tending to one.
For a fixed rectangle, taking the input block after a fixed rescaling and summing its diagonal gives the asserted Lipschitz estimate with a fixed constant.

In the proof of C2131 (8), the polynomial border of the Laurent matrix with pivot size \(l\) factors through \(l+\operatorname{rk}_F A\) columns.
The [substitution argument](../../claims/Yin_C_A0833_v1.md#free-ranks-and-substitutions) keeps the pivot invertible since the substituted letters are unitaries.
Thus subtracting \(l\) gives the upper rank bound even if distinct words acquire the same image.
No lifting of a collected support list is needed here.
Subtracting the ranks from the common input width gives \(\nu_G\ge\nu_F\).
For the original matching law, C2137 (1) with no extra elements, no operations and the fixed matrix form gives equality since the finitely many free words eventually have length at most \(\theta L\).

C1740 (1) supplies a positive exponent for the fixed free matrix of positive rank, with extension to \(u\le2\) by bounded total mass.
At rank zero both evaluations vanish by faithfulness of the free representation.
For the linear cutoff in the proof, with \(h=e^{-c_3L/2}\), the upper bound after subtracting \(\nu_F\) is
\[
  \nu_G-\nu_F+b_G(u)\le C\big(u^\alpha+h^\alpha+h\big).
\]
This covers \(u=0\) and separately bounds both nonnegative terms.
Adding back the omitted atom for the truncated logarithm costs exactly \(s(\nu_G-\nu_F)\) in the difference, while its continuous extension costs \(O(e^{s-c_3L})\) by Lipschitz testing.
For \(s\ge s_0=c_3L/2\),
\[
  P_H(s)-P_H(s_0)=-\int_{s_0}^s b_H(e^{-t})\,dt .
\]
This follows pointwise before integrating, with endpoint equality immaterial in \(dt\).
Both integrands are \(O(e^{-\beta L})\) for \(\beta=\min(1,\alpha)c_3/2\).
Together these bounds give the linear loss in (3).
The free tail is bounded by \(C e^{-\alpha s}/\alpha\).
Choosing \(0<c\le\min(\alpha,\beta)\) yields the final estimate uniformly on \(L\le s\le e^{cL/2}\).
Zero padding preserves positive singular mass, so the free integral sign in C2111 applies, including the empty positive spectrum.
The additive error in the positive mass estimate has infinite integral over an infinite depth interval at fixed \(L\).

### Source coverage

The cited inputs suffice at the scopes below.
I checked the selected proofs and their review bindings at the interfaces used here, retaining the existing reviews for the underlying results.
In particular C1740 uses the [reviewed block count](../../claims/Yin_C_A1739_v1.md#decision-reviewed-word-index) for the premise separated in [R1700](Yin_R_A1700_v1.md#finding).
For the only direct external bound I used the recorded primary-source check of Haa79, Lemma 1.4, printed pp. 285–286, for scalar left convolution on the free basis with counting measure.
I did not re-audit its original proof or the full chains behind the accepted internal inputs.
I found no missing source for this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2143 v1 statement](../../claims/Yin_C_A2143_v1.md#statement) | All graph and uniformity hypotheses, (1)–(3), both spectral directions, absolute values, sign and exact matching nullities. |
| [Finding](#finding) | [C2143 v1 argument](../../claims/Yin_C_A2143_v1.md#argument) | Whole proof including (4)–(5), continuation and gap exclusion, Poisson testing, reverse inclusion, dilation and both depth regimes. |
| [Finding](#finding) | [C2142](../../claims/Yin_C_A2142_v1.md#decision-reviewed-critical-weights) | Common event in (2) for square summable monoid series with fixed rank bound, applied after exponential weighting. |
| [Finding](#finding) | [C2138](../../claims/Yin_C_A2138_v1.md#decision-reviewed-projection-series) | Tree cut with a single source, checking the change to nonreal resolvents of selfadjoint compressions. |
| [Finding](#finding) | [C2131](../../claims/Yin_C_A2131_v1.md#decision-reviewed-support-walks) | Polynomial border in the proof of (8) under arbitrary group substitution, including collisions. |
| [Finding](#finding) | [C1740](../../claims/Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Positive singular mass in (1) for a fixed free rectangular matrix of positive rank. |
| [Finding](#finding) | [C2111](../../claims/Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | Free integral determinant sign with zero omitted, using the finite quotient argument. |
| [Finding](#finding) | [C2137](../../claims/Yin_C_A2137_v1.md#decision-reviewed-exact-marked-ranks) | Original matching law and fixed short word inputs in (1) with no extra generators. |
| [Finding](#finding) | [Haa79](../literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) | Lemma 1.4 for finite support, applied separately to entries of the polynomial test. |
| [Finding](#finding) | [C2106](../../claims/Yin_C_A2106_v1.md#graphs-and-a-count-on-chains) | Graph hypotheses and matching example carried by C2142. |
| [Finding](#finding) | [C2108](../../claims/Yin_C_A2108_v1.md#statement) | Comparison only with qualitative strong convergence and with the additional estimates that require an inner inverse. |
