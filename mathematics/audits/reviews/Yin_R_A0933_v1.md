---
author: Yin
---

# Simultaneous rank maximization with coefficients chosen after the tuple

## Finding

At 2026-12-20T15:34 UTC I independently reviewed both assertions and the whole argument of [C975 v1 as registered at 2026-12-20T15:30 UTC](../../claims/Yin_C_A0975_v1.md#decision-initial).
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I read the claim, its mathematical inputs and the relevant [A0009 scope](../../tasks/Yin_T_A0009_v1.md#contract), formed my initial findings and then checked the applicable findings on the input results.
I received no prior verdict on C975, development dialogue or author defense.

I found no mathematical gap in (1) or (3).
The list \(A\) and the ambient algebra are fixed before the choice of tuple.
The conclusion allows the polynomial and its coefficients in \(E\) to depend on that tuple.
The supremum is internal to each stated domain, with the two asserted coincidences between bounded and affiliated suprema.
This review makes no comparison with suprema over other realizations and does not assess completion of A0009.

### Exceptional set and rank loss

After expansion at real \(t\), complexifying the scalar indeterminates leaves no conjugate of a \(t_i\).
Any conjugate scalar slots are counted in \(p\) before specializing.
For the common left factor \(W\) of [C966](../../claims/Yin_C_A0966_v1.md#recovering-the-algebraic-rank-close-to-the-tuple), the identity
\[
             \sum_a(WD_a)(WD_a)^*=I-W^2\le I
\]
bounds each rectangular coefficient in norm, and \(W^{-1}\) exists in the affiliated algebra.
Thus the [interpolation result of C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) applies with precisely its summed trace and commuting parameters.
On each irreducible component of a sublevel closure the injective evaluation comparison gives \(H_n\operatorname{rk}T(z_0)\le H_{n+l}r\) at a smooth point of putatively greater rank.
The ratio tends to one, excluding that possibility, and lower semicontinuity then excludes greater rank anywhere on the component.
No uniform degree bound over thresholds is needed.

There are finitely many deletion patterns and countably many rational thresholds.
Finite defining equations for each joint sublevel give a single countable coefficient field \(K\) before choosing \(t\) or \(\alpha\).
Each nonzero polynomial over \(K\) has proper real zero set by uniqueness on the real form, using its real and imaginary parts there.
These sets are null by slicing off one variable, since exceptional slices require all its coefficients to vanish.
For any remaining \(t\) and any subsequently chosen \(\alpha\), let \(J\) index a maximal independent sublist over \(K(\alpha)\).
The field \(K(\alpha,t)\) is algebraic over \(K(\alpha,t_J)\), so
\[
       N\le\operatorname{trdeg}_{K}K(\alpha,t)
          =\operatorname{trdeg}_{K}K(\alpha)+\#J\le p+\#J .
\]
Every specialized equation for this deletion lies in \(K(\alpha)[s_j:j\in J]\).
Vanishing at \(t_J\) makes it identically zero, so a rational sublevel separating the restricted ranks at \(t_J\) and \(u_J\) in the proposed direction is impossible.
The set \(J\) may depend on \(\alpha\), while the exceptional set is unchanged.

With the other coordinates set to zero at both points,
\[
 r(u,\alpha)\le r(u',\alpha)+Cp\delta
              \le r(t',\alpha)+Cp\delta
              \le r(t,\alpha)+2Cp\delta .
\]
Indeed each deleted direction has total coordinate rank at most \(\delta\), and the absolute rank difference is bounded by the rank of the difference.
Telescoping each entry and inserting it in its own matrix position verifies (2) even for arbitrary affiliated factors, since products cannot increase either factor's rank and adjoints preserve rank.
This covers \(p=0\), an empty retained sublist when \(p\ge N\), zero directions and constant polynomials.

### Open dense sets

The [FK86 measure topology](../literature/FK86/Yin_U001.md#measure-topology-interface) applies also in every finite matrix amplification, so evaluation is jointly continuous in measure.
In the [C973 cutoff](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set), intersecting the limit's singular subspace for \([a,b]\), \(0<a<b\), with a cut of error at most \(a/2\) costs at most the discarded trace.
The approximant is injective there, and exhaustion gives the lower limit inequality.
Thus bounded spectral truncations in measure recover the same supremum, with selfadjointness preserved when required.
This works for all fixed coefficients in \(E\).

For each rational threshold the same bounded witness and a positive margin persist on a small closed ball of parameters.
Rational balls give a countable cover by interiors, with one witness per ball, or a singleton for no parameters.
The failure set of (4) is closed after projection away from the compact ball.
Diffuseness gives small subprojections in every nonzero remainder, and faithfulness and normality allow a maximal orthogonal family to be grouped into a finite partition.
Each coordinate direction has rank at most \(\tau(e)\), or at most \(2\tau(e)\) after symmetrization.
They sum to the required difference even for unbounded entries, and all are bounded in the norm case.
The path is continuous at zero in the specified topology and reaches the witness at the all-ones vector.
Hence (3) with \(2Cp\delta<\eta\) yields (4) throughout the ball at points in every prescribed neighborhood.

The stated metric induces the measure neighborhoods since a small sum controls both terms and small terms control the sum.
Intersection of cuts gives subadditivity, and Hausdorffness and completeness follow from FK86.
Finite products and the closed selfadjoint parts retain completeness here and in the norm domains.
Only the templates on finite sublists, rational thresholds and parameter balls are counted.
Baire therefore applies without separability of the ambient algebra.
Any strict rank shortfall would be detected by an intermediate rational threshold and a ball containing that parameter.

### Regular and rank closures

The [C837 graph induction](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) is algebraic on right affiliated columns, as used in [C973](../../claims/Yin_C_A0973_v1.md#projections-of-polynomial-systems).
For \(y=T^\dagger v\), the equations \(y=T^*w\) and \(T^*(Ty-v)=0\) put \(y\) on the initial support and specify \(Ty\) on the final support.
The relative inverse there makes the output unique and ensures existence, including singular \(T\).
The full initial summand is the image of \(T^*\), so a witness exists for every input.
Iteration and adjoints suffice for each fixed coefficient, using only finitely many of the original affiliated letters.

Projection of \(\ker B\) onto the input has image exactly \(\ker P\), since every required witness can be chosen independently.
On the kernel of this projection all external intermediate values vanish, leaving the direct sum of the fixed witness kernels of total dimension \(d\).
Image and kernel dimensions add by polar decomposition of the coordinate map restricted to the kernel summand.
Writing \(b,n\) for the widths of \(B,P\) gives
\[
                     \operatorname{rk}B=\operatorname{rk}P+b-n-d .
\]
This check requires uniqueness only of the specified outputs.
In particular the correction is independent of the tested tuple.
For approximants in \(R\), let \(e\) be the sum of the coefficient rank errors with occurrence multiplicities.
By the same product estimate as in (2), the rank error at every tuple is at most \(e\).
The shortfall from the supremum for a maximizing tuple of the approximants is at most \(2e\), tending to zero.
Both steps preserve the common set of tuples.

### Unitaries

The given inverse Cayley formula has the stated sign and is real on the circle off \(-1\).
The maps are norm continuous on their respective domains by bounded inversion.
Moving a small arc by Borel calculus gives a gap in the spectrum at norm cost bounded by the diameter of that arc, including for an atom at \(-1\).
For a bounded selfadjoint \(T_i\), both \(I\pm iT_i\) have bounded inverses, so the equations for the Cayley factors and their adjoints have unique outputs and zero homogeneous kernels.
Keeping the order of factors, the same width calculation now applies with \(d=0\) and arbitrary fixed coefficients in \(E\).
Consequently the images of the selfadjoint maximizers form a norm dense set of maximizers on the Cayley image.
Lower semicontinuity carries the suprema to all unitaries.
The countable open conditions formed with unitary witnesses contain this norm dense set and are open also for convergence in measure.
Their intersection is dense for both topologies and both coefficient extensions above apply again.

### Source coverage

I checked [R164](Yin_R_A0164_v1.md#rank-strata-at-fixed-support), [R924](Yin_R_A0924_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding) and [R931](Yin_R_A0931_v1.md#finding) at the interfaces used above.
I accepted FK86, Sections 1.2 and 1.4–1.5, and [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) at the recorded inspection depths.
The latter apply to the proper regular affiliated ring by the support inverse identities.
I did not re-audit the original source proofs.

I verified [the Noetherian input of C_F0091](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) directly against [Stacks, Lemma 10.31.3](https://stacks.math.columbia.edu/tag/00FM) for finite polynomial rings over \(\mathbb C\).
I also checked [Stacks, Lemmas 9.26.3 and 9.26.5](https://stacks.math.columbia.edu/tag/030D) for the transcendence degree count and [MIT 18.102, Spring 2021, Theorem 34, p. 16](https://ocw.mit.edu/courses/18-102-introduction-to-functional-analysis-spring-2021/8fb8d5c170f1613151aca71de21027bc_MIT18_102s21_full_lec.pdf#page=16) for the Baire theorem named without a locator in C975.
The closed-cover form gives density by application to the complete closure of any nonempty open set, where the original open set is dense.
I accepted these statements at the indicated uses after checking applicability, without a recursive audit of their proofs.
I found no unresolved source premise.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0975_v1.md#statement) | All domains and topologies in (1), bounded and affiliated suprema, arbitrary coefficient placements over the rank closure, and (2)–(3) with post-selected parameters. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0975_v1.md#argument) | Whole proof including the common exceptional set, two deletion costs, density, Baire, graph elimination, rank approximation and both unitary topologies. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Algebraicity for bounded rectangular matrix polynomials in commuting complex parameters. |
| [Finding](#finding) | [C_F0091](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Noetherianity for finite defining sets. |
| [Finding](#finding) | [C973](../../claims/Yin_C_A0973_v1.md#decision-reviewed-compact-projections) | Rank lower semicontinuity and the system identities for affiliated letters. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular generation and projected equations with unique outputs for all inputs. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Complete Hausdorff measure topology, matrix operations and closed selfadjoint parts. |
| [Finding](#finding) | [C966](../../claims/Yin_C_A0966_v1.md#recovering-the-algebraic-rank-close-to-the-tuple) | Common weight and Cayley calculations only. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Support inverses and generation of the regular closure in the C837 induction. |
