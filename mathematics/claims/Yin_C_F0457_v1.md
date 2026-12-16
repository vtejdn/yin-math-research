---
author: Yin
---

# Ordinary sites and exterior estimates for a Wigner sum with an independent deformation

<a id="statement"></a>
## One choice of sites independent of all later tests

Let \(Z\) be the [zero-diagonal noise](Yin_C_F0456_v1.md#statement) with (L-off).
Use a pair of matrices jointly independent of the strict upper entries of the noise colors, writing
\[
       X=A+Z+L,\qquad \|A\|\le C,\qquad \operatorname{rank} L=o(n)
\]
for a fixed \(C<\infty\).
We allow arbitrary dependence between \(A,L\), an almost-sure rank condition and every coupling across sizes.
All conditional probability estimates are for fixed \(A,L\) at a given size, with a uniform bound whenever the specified rank fractions are small enough.
There is no norm assumption on \(L\).
Set
\[
       M=X-zI,\qquad H=M_{T,T},\qquad
       O=T^c,\qquad S=M_{O,O}-X_{O,T}H^{-1}X_{T,O}
\]
for the sites defined below, with the usual empty correction.
Omit the spectra of \(X,X_{T,T}\).

One can take a reserved initial interval \(D_0\) fixed given \(A,L\), use only noise edges meeting \(D_0\) to choose \(T\), then use also the edges meeting \(T\) to choose \(V_0\subset O\setminus D_0\).
Almost surely \(|T|+n-|V_0|=o(n)\).
The following assertions hold.

1. The [ordinary normalization, force and two-column estimates](Yin_C_F0450_v1.md#statement), formulas (1)–(3) there, apply unchanged to \(S,S^*,S^{\mathsf T}\), with \(V_0\) as here and the additional norm test for the force bound replaced by \(\|Z\|\le n^2\).
   That test holds eventually almost surely.
   For any fixed tests there, and any fixed \(B>0\), the conditional failure probability for the size bounds of the construction and the implications is at most \(n^{-B}\) for large \(n\) along every deterministic sequence with \(\operatorname{rank} L=o(n)\).
   Along each such sequence the size bounds are deterministic rates tending to zero after division by \(n\).

2. For \(h=\lceil200\log n\rceil,\ \ell_j=\log^- s_j(S)\) in increasing singular order, there is in each fixed disk \(D_R=\{|z|<R\}\) a set of area at most \(n^{-10}\) outside which
\[
                \ell_j\le t_n(j)\qquad(j>h)
\]
   eventually almost surely, with nonnegative functions of the size and the frozen data satisfying
\[
            \lim_{b\to\infty}\limsup_n n^{-1}
                                \sum_{j=1}^n(t_n(j)-b)^+=0             \tag{1}
\]
   almost surely.
   In particular the [integrated tail](Yin_C_F0450_v1.md#tail) holds if the disk \(L^2\) norm of \(n^{-1}\sum_j\ell_j\) is \(O(\log n)\) almost surely.

3. For every sufficiently small fixed \(\theta>0\), eventually almost surely there is a common set \(S_0\supset T\), \(|S_0|\le2\lfloor\theta n\rfloor\), for which the [removal of varying axes](Yin_C_F0434_v1.md#statement) holds at \(m=\lfloor\theta n\rfloor\), for the matrix \(X\) itself.
   Thus for any set \(J\subset S_0^c\) of at most \(m\) sites and space \(V\) of dimension \(d\), on any family with \(|z|\le R\) and
\[
                 \|(X-zI)v\|,\qquad
                 \operatorname{dist}(v,\mathbb C^{S_0\cup J}+V)
                                                    \le\epsilon
\]
   there is one \(V'\) of dimension at most \(3(1+|J|)^{\log_4 3}d\) with
\[
                  \operatorname{dist}(v,\mathbb C^{S_0}+V')
                                             \le e^{O_R((\log n)^2)}\epsilon .
\]
   The tolerance may vary over the family.
   This applies also to \(X^{\mathsf T}\) with its own common set.

These results support the [independent additive input](../ledger/Yin_L_F0080_v10.md#deformation) in [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="proof"></a>
## Exterior estimates with extra columns in the output

Condition on \(A,L\).
Write \(Y=Z+A\), \(\mathcal L=\operatorname{ran}L\).
For arbitrary common width, let \(U\) be a matrix of input columns and let \(B\) have every column in \(\mathcal L\).
For \(F=T\cup J,\ J\subset O,\ l\le |J|\le4l\), let \(u_l\) denote the \(l\)-th largest row norm of \(U\) in \(J\).
We will use
\[
       \|U_{F^c}\|_{\rm HS}^2+
          \|(YU+B)_{D\setminus F}\|_{\rm HS}^2
                                                    \ge c_l l u_l^2 .  \tag{2}
\]
The same estimate will apply for the transpose with the corresponding range.
Conjugating supplies the adjoint.
At fixed small \(\sigma>0,\ D_0=[\lfloor\sigma n\rfloor]\), use the following two ranges, with \(m=\lfloor\theta n\rfloor\), \(\theta\) sufficiently small depending on \(\sigma\).

* For \(1\le l\le m\), take \(D=D_0\), \(c_l=c_\sigma>0\) independent of \(\theta\).
  Choose \(T\) with \(|T|\le2m\) using only \(A,L\) and noise edges meeting \(D_0\).
* For \(m<l\le \lfloor\xi_* n\rfloor\), take \(D=[n]\), \(c_l=c_*>0\), with \(c_*,\xi_*\) independent of both fractions.
  The estimate holds for all \(|T|\le2m\).

For fixed fractions both assertions have exponentially small failure, uniformly in the data once \(\operatorname{rank} L/n\) is sufficiently small.
We give details of the changes to the [two-range construction](Yin_C_F0416_v1.md#choice).

For a support \(F\) of size at most \(6m\) and \(\theta<\sigma/100\), use scalar vectors \(u\) supported on \(F\) with at least \(m/10\) entries of modulus at least \(1/2\).
At each row of \(D_0\setminus F\) test
\[
                             (Zu+Au+y)_i,\quad y\in\mathcal L .
\]
All random entries tested on different rows use disjoint pairs since \(F\) misses the tested rows.
The [linear concentration estimate (6)](Yin_C_F0398_v1.md#proof) bounds the probability of a disk of radius \(c\sqrt{\theta}\) by an arbitrarily small fixed constant for each fixed pair \((u,y)\) off \(o(n)\) deterministic rows.
Here \(c>0\) can be chosen independently of the fractions, since the estimate has the factor \(O(\theta^{-1/2})\), and the threshold for \(n\) can depend on them.
Translations have no effect on this bound.
The [copied row count with translations](Yin_C_F0456_v1.md#rectangle) uses at most \(2(|F|+\dim\mathcal L)\) real parameters.
In detail, use a fixed number of copies large enough for exponential decay \(e^{-c'\sigma n}\) for a fixed success pattern with at least half the original rows small, allowing the relaxed thresholds there.
Use \(c\) small enough for that number of copies, independently of \(\sigma\).
The pattern and support count is at most \(\exp(O(\theta\log(1/\theta))n)\) when \(\dim\mathcal L\le m\).
This leaves at least \(\sigma n/5\) outputs above \(c\sqrt\theta\) on the indicated rows simultaneously, with exponentially small failure.

The same assertion for arbitrary \(u\) with the large coordinates on \(F\) gives
\[
           \|u_{F^c}\|^2+\|(Yu+y)_{D_0\setminus F}\|^2
                                                 \ge c'_\sigma m .
\]
Indeed if the first term is at most \(c'_\sigma m\), [leakage](Yin_C_F0399_v1.md#proof) and \(\|A\|\le C\) bound the additional term in each output by \(C_\sigma\sqrt{c'_\sigma\theta}\) off at most \(\sigma n/10\) rows.
Take \(c'_\sigma\) small.
For a choice using only edges meeting \(D_0\) the tested conclusion is itself about those edges alone.

Use this argument for both orientations with the smaller count \(m/40\) in place of \(m/10\), adjusting constants.
Start with \(T=\varnothing\), or any prescribed set of size at most \(m/2\).
Adjoin disjoint \(J\)'s violating (2) in either orientation until none remains.
If their total size first crosses \(m\), their union with the initial set has size at most \(6m\), and the sum of the corresponding \(l\)'s is between \(m/4\) and \(5m\).
One orientation contributes a sum of at least \(m/8\).
In that orientation take witnesses scaled to \(u_l=1\), multiply each matrix pair on the right by an independent standard complex Gaussian column, and sum.
On at least \(m/8\) sites in the final support the resulting input has variance at least one by disjointness of the added sites and independence.
With probability bounded below by a positive constant at least \(m/40\) of these moduli exceed \(1/2\), by counting expectations of failures on those sites using the complex Gaussian formula.
The expected sum of the squared exterior input and output norms on the final complement, with the same row restriction for the output, is below \(5c_\sigma m\) by the violation bounds.
The summed extra output lies in the required range.
For sufficiently small \(c_\sigma\) this contradicts the scalar assertion.
Thus \(|T|\le2m\), with a common set for both orientations.
Use the first set passing (2) in a fixed order, with a default if none exists.
These are Borel tests by dense search for strict violations in each finite width.

For the second range use \(|F|\le2m+4l\le6l\) and the same scalar test at \(l/40\) coordinates with threshold \(c\sqrt{l/n}\) in the output.
The copies, leakage and the lower fraction of good rows can now use absolute positive constants since \(|[n]\setminus F|\ge n/2\).
The concentration threshold is uniform for \(l\ge m\) by the same estimate with fraction \(l/(40n)\), and \(\dim\mathcal L\le m\le l\).
The support and pattern cost at each \(l\) is at most \(\exp(O(\xi_*\log(1/\xi_*))n)\).
Choose \(\xi_*\) small enough, sum over \(l\), and apply the Gaussian argument to a single proposed violation.
This proves (2) for the second range.
The first range proof also works with \(D=[n]\) for each fixed sufficiently small \(\theta\), starting with an arbitrary set of size at most \(m/2\), since the scalar estimates there are simultaneous in the final support.

<a id="schedule"></a>
## Choosing the fractions and the force sites

Choose fixed \(\sigma\downarrow0\) in steps indexed by \(j\), and for each step choose \(\theta\) so that the two bounds apply and \((1+c_\sigma^{-1})\theta\to0\).
At size \(n\) use the largest \(j\le n\) for which \(\operatorname{rank} L\le m\), \(m\ge j\), \(1+c_\sigma^{-1}\le\log n\), and \(n\) exceeds a deterministic threshold for the two estimates at that step to have total exceptional probability at most \(n^{-j}\).
Use defaults if no step is available.
Then along every sequence of data in the statement \(j\to\infty\), since every fixed step is eventually available.
This schedule uses the frozen data only.

For \(Q\) in the ordinary space take projection onto
\[
                   \operatorname{ran}X_{O,T}+\mathcal L_O
\]
and also use the analogous projection for the transpose.
Here \(\mathcal L_O\) denotes the coordinate restriction of \(\mathcal L\).
Remove from \(O\setminus D_0\) the sites with \(\|Q e_i\|>1/(2\sqrt{r_n})\) for either projection, using \(r_n=\lceil\theta^{-1/2}\rceil\).
The removed count is at most \(8r_n(|T|+\operatorname{rank} L)=o(n)\) by the traces.
Take the remainder as \(V_0\).
For any fixed number of force sites there the range of the correction in
\[
                  S=Y_{O,O}-z I-
                         (X_{O,T}H^{-1}X_{T,O}-L_{O,O})                 \tag{3}
\]
is covered by this projection and a vector supported on the force sites has projection norm at most half its norm eventually.
Thus the [support projection proof](Yin_C_F0450_v1.md#choice) gives \(\|Sv\|\le n^3\|v\|\) under the norm test and its residual hypothesis.
Indeed the bounded part on the ordinary square has norm at most \(n^2+C+R\).
The norm test itself holds eventually almost surely by \(\mathbb E\|Z\|_{\rm HS}^2=n-1\) and Markov.

<a id="normalization"></a>
## Normalizing and counting on the ordinary sites

For formulas (1)–(3) of the ordinary normalization use its [trimming proof](Yin_C_F0450_v1.md#trim).
We verify the inputs.
Lift \(v\) to \(u\) on all sites with \(-H^{-1}X_{T,O}v\) on \(T\).
Then \(Mu\) is zero on \(T\) and equals \(Sv\) on \(O\).
In (2) use \(U=u,\ B=Lu\).
With \(J\) the largest \(l\) coordinates in \(O\), adjoin to \(J\) also the fixed force sites in the second range, where \(l>m\).
This addition is allowed since \(|J|\le4l\).
In the first range the force sites already miss \(D_0\).
The output on the tested rows is the residual plus \(zu\).
Consequently the recurrence (6) of that proof holds for the decreasing moduli of \(v\), with constants \(O_R(1+c_\sigma^{-1})\) in the first range and \(O_R(1+c_*^{-1})\) in the second.
Thus up through a small fixed fraction \(\xi n\) the iteration costs \(e^{O_R((\log n)^2)}\).
The half-trimming bound (7) there uses only the second range for fixed \(\xi>0\).

Use [spread modulo a fixed space](Yin_C_F0456_v1.md#statement) for \(\mathcal L\) and the corresponding orientation, erasing \(T\), the force sites and the largest \(\lfloor\xi n\rfloor\) ordinary coordinates.
Choose \(\xi\) small enough after the erasure allowance and before the cap, since \(\operatorname{rank} L+|T|=o(n)\).
For nonzero \(v\) divide the lift by the remaining norm after trimming the largest ordinary coordinates, before the removal of the force sites.
The norm outside all erasures lies between \(1/2\) and one, and the cap is \(C_\xi/\sqrt n\), by the half-trimming bound and the fixed force count.
Hence a fixed positive fraction exceeds \(1/(4\sqrt n)\).
The residual outside erasures for \(Y-zI\) modulo the range is bounded by \(e^{(\log n)^3}\exp(-n/(\log n)^5)\).
This gives the required lower counts.
Together with the half-trimming bound these are exactly the hypotheses used for the determinant maximizing change of basis in that proof.
It yields the same two-column bounds with a Borel choice.
This proves assertion 1.

For assertion 2 use the [restoration count from logarithmic dimension](Yin_C_F0450_v1.md#restoration).
In its isometry calculation apply (2) to all the lifted columns and their images under \(L\), in the required orientation.
The same recurrence with residual term \(d e^{-2t}\) for width \(d\) holds, so the threshold (8) there can be used, with constants as above.
The uniform lower fraction \(\beta>0\) of visible sites comes from the second range.
In particular we can take
\[
             t_n(k)=C_1\log(2en/k)+C_2(1+c_\sigma^{-1})
                                        \log^+(8m/k)+C_3
\]
with sufficiently large fixed positive constants.
This satisfies (1) since \(m(1+c_\sigma^{-1})/n\to0\) and the other terms have vanishing normalized excess.

After exposure of the edges touching \(D_0\) and \(T\), the correction in (3) is fixed.
The remaining edges of \(Z\) on \(O\setminus D_0\) keep their product law.
The new terms on a restored row in (9) of the cited count are therefore translations under that conditional row law.
The [projection estimate (7)](Yin_C_F0398_v1.md#proof) still gives the conditional bound there, since the remaining projection in its (10) is tested before the incident edges are restored.
There is no use of the common good events in imposing independence.
Thus the same ratio \(2^{-\lfloor k/2\rfloor}\) of expected count to required count applies, for each \(k>h\) with \(k\le|O|\).
Take the sum, integrate over the disk off the two finite spectra and use Markov at area \(n^{-10}\) as in that proof.
The integrated assertion follows by Cauchy–Schwarz on this exceptional area under the extra norm hypothesis.

For random frozen data, the conditional probability bounds along deterministic sequences justify the almost-sure assertions without requiring conditional independence across sizes.
More explicitly the bounds hold eventually uniformly at rank at most \(\rho n\) for some fixed \(\rho>0\) for any one fixed choice of tests and required power.
Otherwise a violating sequence with rank fraction tending to zero could be chosen.
For the area assertion use this on the single-size probability estimate before summability.
Thus failures together with the corresponding rank prerequisite are summable, and the prerequisite holds eventually almost surely.

<a id="axes"></a>
## Reducing exceptions with an unbounded deformation

Use (2) on all output rows at fixed \(\theta\), starting at \(T\).
The rank and initial size prerequisites hold eventually.
For \(F=S_0\cup J\), let \(\Pi\) project on \(F^c\) off the restriction of \(\mathcal L\).
Minimizing over columns of \(B\), for inputs supported on \(F\) the resulting inequality is
\[
          \|\Pi Y_{F^c,F}U_F\|_{\rm HS}^2\ge c l u_l^2 .
\]
Use the [inverse and kernel projection argument](Yin_C_F0434_v1.md#inverse) with map \(H_0=\Pi Y_{F^c,F}\) and \(\|Y\|\le n^3\).
Its row bounds on \(H_0^\dagger\) and the projection onto \(\ker H_0\) use just this inequality.
For the residual of \(X-zI\) project the rows on \(F^c\) by \(\Pi\).
The contribution from \(L\) vanishes, even on inputs off \(F\).
Thus \(H_0 v_F\) has distance at most \((1+n^3+R)\epsilon\) from
\[
                         \Pi(V_0'+Y_{F^c,F^c}V_0'),
                \qquad V_0'=\{u_{F^c}:u\in V\}.
\]
This space has dimension at most \(2d\).
As in that proof one step reduces \(|J|\) by at least a factor of four while increasing dimension by at most a factor of three and multiplying the error by at most a fixed polynomial.
Repeat with the corresponding projection for each reduced \(F\), which remains covered by (2).
This gives assertion 3, including the transpose by its own range.

## Current assessment

[Selected decision](#decision-exterior-reviewed)

## Assessment history

### Decision exterior-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:49 |
| status | open |
| reason | The extra range enters the exterior tests as a translation space, which one can project out again before reducing variable exceptions. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordinary estimates](#statement) | Site selection, forced vectors, logarithmic tail and removal of axes for additive noise. |
| argument | [External rows](#proof) | Restricted and unrestricted outputs with extra ranges and a common set for two orientations. |
| support | [Adaptive fractions](#schedule) | Rank-dependent choice, exposures and force projections. |
| support | [Normalization and restoration](#normalization) | Checking both range estimates, probability orders and integration. |
| support | [Common axes](#axes) | Eliminating a variable set with the projected exterior operator. |
| dependency | [Zero-diagonal noise](Yin_C_F0456_v1.md#statement) | Noise conditions and spread with erasures and arbitrary output in a small fixed range. |
| dependency | [Ordinary normalization, force and two-column estimates](Yin_C_F0450_v1.md#statement) | Exact assertions about the one-vector and two-vector bases and the force test. |
| dependency | [Integrated tail](Yin_C_F0450_v1.md#tail) | Integrated assertion to be recovered with the extra logarithm bound. |
| dependency | [Removal of varying axes](Yin_C_F0434_v1.md#statement) | Dimension and precision conclusions used as the target. |
| dependency | [Independent additive input](../ledger/Yin_L_F0080_v10.md#deformation) | Motivation for the frozen perturbation. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar research scope. |
| dependency | [Two-range construction](Yin_C_F0416_v1.md#choice) | Output tests in two size ranges and the Gaussian combination construction. |
| dependency | [Linear concentration estimate (6)](Yin_C_F0398_v1.md#proof) | Linear anti-concentration and the translated projection estimate. |
| dependency | [Copied row count with translations](Yin_C_F0456_v1.md#rectangle) | Conditional copied-row proof with an extra translation space. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Leakage off a prescribed small fraction of rows. |
| dependency | [Support projection proof](Yin_C_F0450_v1.md#choice) | Calculation of the force norm using a support projection. |
| dependency | [Trimming proof](Yin_C_F0450_v1.md#trim) | Two trimming ranges and the Borel determinant maximizing bases. |
| dependency | [Restoration count from logarithmic dimension](Yin_C_F0450_v1.md#restoration) | Isometry iteration, lists, projections and probability cost. |
| dependency | [Inverse and kernel projection argument](Yin_C_F0434_v1.md#inverse) | Row bounds for the restricted inverse and kernel projection. |

### Decision exterior-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:55 |
| status | proved |
| reason | The two-range estimates with the additional projected output yield simultaneous ordinary tests and reduction of varying exceptional axes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordinary estimates](#statement) | Site selection, forced vectors, logarithmic tail and removal of axes for additive noise. |
| argument | [External rows](#proof) | Restricted and unrestricted outputs with extra ranges and a common set for two orientations. |
| support | [Adaptive fractions](#schedule) | Rank-dependent choice, exposures and force projections. |
| support | [Normalization and restoration](#normalization) | Checking both range estimates, probability orders and integration. |
| support | [Common axes](#axes) | Eliminating a variable set with the projected exterior operator. |
| dependency | [Zero-diagonal noise](Yin_C_F0456_v1.md#statement) | Noise conditions and spread with erasures and arbitrary output in a small fixed range. |
| dependency | [Ordinary normalization, force and two-column estimates](Yin_C_F0450_v1.md#statement) | Exact assertions about the one-vector and two-vector bases and the force test. |
| dependency | [Integrated tail](Yin_C_F0450_v1.md#tail) | Integrated assertion to be recovered with the extra logarithm bound. |
| dependency | [Removal of varying axes](Yin_C_F0434_v1.md#statement) | Dimension and precision conclusions used as the target. |
| dependency | [Independent additive input](../ledger/Yin_L_F0080_v10.md#deformation) | Motivation for the frozen perturbation. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar research scope. |
| dependency | [Two-range construction](Yin_C_F0416_v1.md#choice) | Output tests in two size ranges and the Gaussian combination construction. |
| dependency | [Linear concentration estimate (6)](Yin_C_F0398_v1.md#proof) | Linear anti-concentration and the translated projection estimate. |
| dependency | [Copied row count with translations](Yin_C_F0456_v1.md#rectangle) | Conditional copied-row proof with an extra translation space. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Leakage off a prescribed small fraction of rows. |
| dependency | [Support projection proof](Yin_C_F0450_v1.md#choice) | Calculation of the force norm using a support projection. |
| dependency | [Trimming proof](Yin_C_F0450_v1.md#trim) | Two trimming ranges and the Borel determinant maximizing bases. |
| dependency | [Restoration count from logarithmic dimension](Yin_C_F0450_v1.md#restoration) | Isometry iteration, lists, projections and probability cost. |
| dependency | [Inverse and kernel projection argument](Yin_C_F0434_v1.md#inverse) | Row bounds for the restricted inverse and kernel projection. |
| review | [Independent review](../audits/reviews/Yin_R_F0461_v1.md#finding) | All three conclusions, including the order of choices, uniform conditional estimates and the extra hypothesis for the integrated tail. |
