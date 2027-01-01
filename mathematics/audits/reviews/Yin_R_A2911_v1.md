---
author: Yin
---

# Joint ranks, conditional moments and logarithms at a central power

## Finding

At 2027-01-01T14:30 UTC I independently checked the full [statement](../../claims/Yin_C_A2921_v1.md#statement) and [argument](../../claims/Yin_C_A2921_v1.md#argument) of C2921 v1, dated 1 January 2027, for Yin.
I was a separate agent outside proof development.
I received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the indicated mathematical inputs, without development discussions, assessments or prior review conclusions.
I find the assertions supported at their stated scope.
The rank step is compressed and uses the common marginal in addition to absolute continuity, as detailed below.

### The two angular laws and the ranks

The [tree bound](../../claims/Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) applies on each right coset of the free factor.
It puts the spectrum of \(P\) strictly inside \((3,33)\), and its augmentation is \(17-16=1\).
The coefficient at \(a^j\) excludes a polynomial relation of degree \(j\), so faithfulness and positivity give infinite support also for the law of \(P^2\).
This makes the Gram matrix for \(1,r^2,\ldots,r^{2N}\) strictly positive.
The direct factors give the two independent Haar variables and the independent radius used in (5).

For small \(t>0\), the bound on \(H\) and \(0<K_{u/r}<2\) give the claimed positive densities in the second coordinate, of mass one.
At \(H=t=1\) positivity follows separately from the same strict kernel bound.
The [Poisson moments](../../claims/Yin_C_F0835_v1.md#sweeping) contribute \(r^{p+q}(u/r)^{p-q}=u^{p-q}r^{2q}\) for \(p>q\).
Thus the Gram equations cancel precisely the required changes for \(q\le N\), including all analytic moments.
Equal exponents use only the radii, and the remaining cases follow by conjugation and averaging over the roots.
The countable tests can use a common set of full measure.
Conditional quantiles are measurable even for the point mass used in (4), and sharing the uniform variable preserves both diagonal laws under the summed trace.
Coefficient conjugation acts on a function \(b(g,c,P)\) by \(\overline{b(\bar v,\bar z,r)}\) in the spectral variables \((v,z,r)\) of \((g,c,P)\).
The conjugate prescription on the lower semicircle therefore yields real coefficients for the symmetric angle laws.

For the root mixtures, averaging over \(z\) gives uniform angles at each radius, while the positive Haar component and absolute continuity of the angular perturbation give equivalent joint laws.
Here is the detail needed when integrating ranks.
Write \(\sigma\) for the common unconditional spectral measure, of mass two.
The reference joint measure is \(\sigma\otimes m\).
At each fixed \(\lambda\), all minors of the rectangular polynomial test are Laurent polynomials in \(z\).
The maximum size \(b(\lambda)\) of a minor nonzero as a polynomial is measurable by testing its finitely many coefficients, with value zero if all entries vanish.
The pointwise rank equals \(b(\lambda)\) except possibly at finitely many \(z\), by the root bound also used in [C2426](../../claims/Yin_C_A2426_v1.md#logarithms-on-the-translates).
Fubini and absolute continuity transfer this equality to both laws.
The two initial support traces are therefore both \(\int b\,d\sigma\).
Equivalence of measures alone would not ensure equal integrals of a varying rank function.

### The logarithms and the integral restriction

The circle formula in C2426 gives mean zero for the first reference coordinate and \(D\log r\) for the second.
The zero set is null for the reference and hence also for the perturbed law, proving injectivity by faithfulness.
In the perturbation the substitution \(v=\log(1/|\theta|)\) gives a finite density proportional to \(v^{-2}\) on \(v>1\) and infinite first moment.
Since \(|e^{i\theta}-1|\) is comparable to \(|\theta|\), this gives infinite negative logarithm with weight \(t>0\).
The uniform law on \(\epsilon<|\theta|<2\epsilon\) instead contributes \(t\log\epsilon+O(1)\) to the logarithm for fixed \(D,N,t\).
The outer radius stays uniformly away from the zero set.
An integral unitary \(V=\sum_x n_x x\) of size one has a single signed group coefficient since \(\sum_x n_x^2=\tau_W(V^*V)=1\).
Torsion-freeness modulo \(\langle c\rangle\) gives either a point mass or vanishing nonconstant conditional Fourier coefficients for such a unitary.
The first perturbed coordinate is diffuse with nonzero conditional moment \(t z\,\mathbb E\cos\theta\) at order \(D\), excluding this possibility.

### Finite approximations

The two real skew-adjoint blocks square to \(-I\), have zero diagonal and multiply to \(\operatorname{diag}(U',U'^*)\).
In size eight the [rotation construction](../../claims/Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation) and the [zero-diagonal exponential estimate](../../claims/Yin_C_A2870_v2.md#approximation-up-to-a-diagonal-orthogonal-matrix) use only finite real coefficient approximation, shifts and products of unitaries.
They require no factor hypothesis on \(W\).
Right multiplication by \(|B|^{\oplus4}\) preserves convergence and gives the exact absolute value since the approximants on the left are unitary.
Commutation of the limiting polar unitary with the radius gives the stated adjoint summands.
Small paired rotations have both off-diagonal blocks invertible, an open condition available to the scalar dyadic words.
The bound \(\sup_w\|L_i(w)-I\|\le2\|R_i-I\|\) on the circle yields the claimed convergence and the tensor product gives 32 copies of \(|B|\), with 16 copies each of \(T,T^*\) in the limit.
Conjugation preserves the reference fiber laws and exchanges the two exponents.
Telescoping uniformly bounded products in trace square norm also permits a bounded test function of \(c\).

At \(x\ne1\) the determinant at \(w=1\) is \((x-1)^8\).
At \(x=1\) the two commutator blocks are the off-diagonal blocks of \(R_i\) scaled by \(1-w\) and \(w-1\).
This excludes eigenvalue one for \(w\ne1\), while near one continuity excludes all other \(D\)-th roots of unity.
The exponents in the determinant lie in \([-8D,8D]\), so compactness gives a positive minimum of the maximum coefficient modulus for fixed \(i,D\).
The [coefficient bound (5)](../../claims/Yin_C_A1614_v1.md#sparse-coefficients) therefore gives the required lower bound uniformly in \(|x|\le33^D\).

For [C1511 (1)](../../claims/Yin_C_A1511_v1.md#statement) the sole operator input is the bounded \(c^{-1}V_i^D\) in the size-eight algebra, of norm at most \(33^D\).
The outer matrix polynomial uses only scalar coefficients and this input.
Normalizing the inner trace and then multiplying by eight gives exactly the Brown mass eight and the full summed logarithm in size 64.
The independent central Fourier variable permits integration first with continuous cutoffs.
A common upper bound then permits decreasing convergence and interchange of the two integrations after subtraction from that bound.
The coefficient estimate proves finiteness for each approximant and excludes a kernel.
Uniform bounds and convergence in trace square norm give convergence of all Gram moments and hence of continuous singular value tests.
Each cutoff bounds the limsup from above, and the \(T\) summand drives these bounds to minus infinity.
Clearing a common denominator of the difference adds \(64\log q\), with no uniform control here.

### The sparse equation

Oddness gives \(1\le p_j\le(D-1)/2\) and pairs the \(j\)-th binomial coefficient with the opposite sign at \(s-j\).
This verifies the \(s+1\) distinct terms and (6).
All derivative cosines at \(\theta\) are positive and nondecreasing with \(j\).
Since \(\binom{s}{m_0-1}/\binom{s}{m_0}=m_0/(m_0+2)\), pairing from the end leaves at least \(2/(m_0+2)\) of the last derivative magnitude, including at \(s=3\).
The derivative variation relative to \(K\) is bounded by \(C s^2(2\pi/D)^s\), uniformly small since successive terms decrease geometrically for large \(D\).
The change on each half interval is at least \((\pi/D)^s\), exceeding the possible central residual.
This gives a unique measurable root there.
Its error bound implies \(\log^-|u^D-z|\ge s\log(D/\pi)-\log(Cs)\), sufficient uniformly in \(s\).
The first coordinate has mass one and the other never enters the small-value set.
The [estimate behind C2918 (5)](../../claims/Yin_C_A2918_v1.md#estimates-for-a-growing-number-of-terms) uses only the Haar central marginal of mass two and the phase equation here.
With \(s+1\) terms, distinct collected frequencies give \(R_0\le\max(1,\pi(s+1)/2)\), yielding the matching upper bound and excluding a kernel.

### Source coverage and limits

I found the fixed mathematical inputs applicable as cited and no unresolved source requirement for these new arguments.
I checked the invoked interfaces, without re-auditing the upstream chains or their external originals.
[C855](../../claims/Yin_C_A0855_v1.md#statement) changes the trace and [C2689](../../claims/Yin_C_A2689_v1.md#simultaneous-arithmetic-properties) concerns other moment and arithmetic tests.
Both are comparisons.
The [central loss test](../../claims/Yin_C_A2918_v1.md#what-survives-on-the-bounded-input) supplies the comparison scale.
The operator and dyadic examples leave both integral torsion-free questions open.
This finding covers C2921 v1 only and gives no completion review of A0006.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2921_v1.md#statement) | All hypotheses and assertions, including (1)–(4), ranks and the limits of the examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2921_v1.md#argument) | Entire proof and the applications of the fixed inputs identified above. |
