---
author: Yin
---

# Ordinary mean potentials for Moore–Penrose outputs with fixed Wigner laws

## Finding

At 2026-12-26T14:26 UTC a separate Codex agent for Yin independently reviewed the full [criterion and proof](../../claims/Yin_C_F0616_v1.md#statement) of 2026-12-26T14:17.
The reviewer had no part in developing the argument and received the fixed candidate, its specified mathematical inputs and the applicable rules without proposer discussion, defenses or prior review findings.

**The argument is valid at the stated scope.**
The equivalence concerns a guarantee over all fixed laws for one realization, with Moore–Penrose evaluation on every sample.
The growth bounds are sharp over realizations of the given exponent.
No gap remains for this Claim.
This finding covers the fixed-law question on Axis C for this prescription and leaves the broader Task open.

### From spectral growth to moments

The affine expression with one Moore–Penrose inverse is covered by the finite test at every rank.
Restriction to exact tuples gives the hypothesis for compact free support in the exact criterion, since its auxiliary bounded inputs have the same free limit.
Only the all-rank test supplies the exponent used here.
At exponent zero the common deterministic disk allows a single cutoff for any continuous test, and weak convergence and bounded convergence suffice.

For \(\gamma>0\), setting \(u=e^t\) in (3) gives the excess comparison with factor \(C_2/(m\gamma n)\) for \(y=\gamma^{-1}\log^+(|z|/C_1)\) against \(x_{jl}=\log^+s_l(W_j^{(n)})\).
The convex interpolants can be taken separately on the bounded lists in each realization.
For \(p=1,2\), applying the comparison to \((e^{py}-e^{pt})_+\) yields
\[
 \int_{|z|>C_1e^{\gamma(t+1)}} |z|^{p/\gamma}\,d\nu_n
 \le \frac{C_1^{p/\gamma} C_2}{m\gamma(1-e^{-p})n}
 \sum_{j,l}s_l(W_j^{(n)})^p\mathbf1_{\{s_l(W_j^{(n)})>e^t\}} .
\]
Thus the sample first-power tails for finitely many colors and the all-size weak limit give one event for all tests in the first row, for each allowed coupling.
The mean second-power tails give absolute mean convergence by cutoff, hence convergence in probability and against the mean probabilities.
For \(r\ge1\) Jensen bounds the \(r\)-th power of a tail integral by the integral of the \(r\)-th power, which the same estimate controls under the third row.
For \(0<r<1\) concavity gives \(\mathbb E|I_n|^r\le(\mathbb E|I_n|)^r\).

In particular \(\ell(\nu)=\int\log^+|z|\,d\nu\) converges along the samples almost surely and in every positive finite absolute error moment.
The kernel bound gives a deterministic bound for the centered potential errors in each finite disk \(L^q\), including \(q=1\).
Their almost sure convergence therefore passes to every positive finite moment.
Restoring the scalar costs \(|D_a|^{1/q}|\ell(\nu_n)-\ell(\mu)|\) in norm, proving (1).

### Sharpness for general envelopes

For \(\gamma=A/d>0\) the cyclic example has scalar characteristic polynomial \(\lambda^d-x^A\), so the scalar line attains the exponent in the cited polynomial result.
Diagonalizing the Hermitian input shows that the statistic for \(f(z)=b(|z|)\) equals \(n^{-1}\sum_i h(|\lambda_i(W)|)\) with \(h(s)=b(s^\gamma)\).
Each input eigenvalue contributes \(d\) roots counting multiplicity, including at zero.
The word realization has a unit upper triangular denominator, hence no change of spectrum under this prescription.

As a check on necessity even for irregular envelopes, let \(K>2\int b(|z|)\,d\mu(z)+2\).
If \(h(s)/s\) is unbounded at infinity, choose \(s_j\to\infty\) so that the integers \(N_j=\lfloor h(s_j)/K\rfloor\) give disjoint blocks \([N_j,2N_j]\) and \(\sum_j(s_j/N_j)^2\) is arbitrarily small.
Put symmetric raw upper mass \(N_j^{-3}\) in total at modulus \(\sqrt{2N_j}s_j\).
This costs \(2(s_j/N_j)^2\) in variance.
At each size \(n\) in the block an occurrence among the independent upper entries has probability at least \(1-(1-N_j^{-3})^{n(n-1)/2}\ge c/N_j\).
It forces \(\|W\|\ge s_j\) and a statistic at least \(h(s_j)/n\ge K/2\).
Independent sizes give infinitely many such occurrences almost surely.

If \(h(s)/s^2\) is unbounded at infinity, take instead \(\sum_j s_j^2/N_j\) arbitrarily small and mass \(N_j^{-2}\) at \(\sqrt{N_j}s_j\).
At size \(N_j\) the occurrence probability stays bounded away from zero, defeating convergence in probability and hence every positive absolute error moment.
For the mean, and more generally when \(r\ge1\) and \(h(s)^r/s^2\) is unbounded at infinity, select \(h(s_j)^r/s_j^2\ge 8^j\) with \(s_j\to\infty\).
Give modulus \(j s_j\) mass \(2^{-j}/(j s_j)^2\) for sufficiently large \(j\).
At each fixed \(n\ge2\) one specified raw upper entry of this modulus forces \(\|W\|>s_j\) once \(j>\sqrt n\).
The resulting \(r\)-th absolute error moment is at least \(4^j/(j^2(2n)^r)\) for all sufficiently large \(j\), hence infinite.
For \(r=1\) the nonnegative radial integral itself has infinite mean.
In each check the masses fit in a single symmetric real upper law completed to variance one by opposite atoms, with zero diagonal.
These checks require no regular variation of \(b\).

### Necessity on the full finite domain

Failure gives one fixed dimension \(d\) by finite compression.
Monotonicity and unboundedness of \(b\) allow the two lower bounds at the same eigenvalue for each \(l\).
Orthogonal direct sums preserve that eigenvalue under zero padding even if either denominator is singular.
For either common law, the prescribed absolute moment of order \(p>0\) is at most
\[
 2g\epsilon t^p\sum_{n\ge d,l\ge1}2^{-n-l}n^{p/2-2},
\]
and the analogous mass bound uses \(p=0\).
If the upper mass and second moment are \(M_0,M_2<1/2\), the remaining mass split at \(\pm\sqrt{(1-M_2)/(1-M_0)}\) gives the required centered variance-one law.
The diagonal completion stays real and centered.

There are \(gn(n+1)/2\le gn^2\) independent coordinates and repetitions only increase the mass at a required value.
At fixed \(n\ge d\) the logarithm of the probability lower bound is \(-gn^2 l\log 2+O_n(1)\).
The centered kernel inequality bounds the disk norm below by \(|D_a|^{1/q}(e^{l^2}/(mn)-\ell(\mu))-C_{a,q}\), with \(\ell(\mu)<\infty\).
Each positive moment lower bound in (2) therefore diverges as \(l\to\infty\), even for arbitrarily small positive \(r,\alpha\).
Disjoint events and independence between sizes are unnecessary.
One pair of laws for each envelope works across colors, sizes and all the displayed parameters.
The conclusion for \(b\) uses only the sample integral.
The almost sure limits from the fixed-law theorem are compatible with these infinite moments.

### The two denominator tiers

The exact and affiliated inverses of the triangular block have rows \((U^{-1},-U^{-1})\) and \((0,V^{-1})\), so the output vanishes.
The semicircle support gives bounded free inverses at \(c=3\), while the density near zero gives injectivity and unbounded inverse at \(c=0\).
Both admit singular finite inputs.
At \(x_2=c,\ x_1=c+\eta\) for real \(\eta\ne0\) the pseudoinverse is \(\operatorname{diag}(1/\eta,0)\).
The output is \(1/\eta\), giving unbounded spectral radius on a fixed ball in both tiers.

### Source scope

The four direct dependencies Yin_C_F0614_v1, Yin_C_F0615_v1, Yin_C_F0593_v1 and Yin_C_F0393_v1 were used as proved inputs at the indicated interfaces.
The linked model, tier definitions, scalar-line hypothesis and word realization match these uses.
No missing source or unresolved premise was identified in this deduction.
The review does not repeat the transitive proof and literature audits of those inputs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0616_v1.md#statement) | Full equivalence, all growth and moment bounds, sharpness, common atomic laws and pathwise limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0616_v1.md#argument) | Whole proof, including support, normalized excess comparison, transfer, cutoffs, sharpness and restoration of the scalar. |
| [Finding](#finding) | [Atomic witnesses](../../claims/Yin_C_F0616_v1.md#atoms) | Fixed dimension, padding, simultaneous laws, integrability of entries and divergence for every parameter. |
| [Finding](#finding) | [Zero example](../../claims/Yin_C_F0616_v1.md#difference) | Exact and affiliated evaluations and singular scalar inputs for both shifts. |
| [Finding](#finding) | [Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Ordinary disk moments and unbounded tests at fixed laws. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Definitions of the two nonuniversal denominator tiers only. |
| [Finding](#finding) | [Fixed model](../../claims/Yin_C_F0604_v1.md#statement) | Raw entry laws, independence, normalization and coupling convention only. |
| [Finding](#finding) | [Moore–Penrose theorem](../../claims/Yin_C_F0614_v1.md#statement) | Affine inputs, free logarithmic moment, normalized probabilities and weak convergence through all sizes. |
| [Finding](#finding) | [Planar limits](../../claims/Yin_C_F0614_v1.md#plane) | Almost sure ordinary potentials and logarithmic tests on one event. |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_F0615_v1.md#statement) | One-size witnesses, least exponent and singular list inequality on all rank strata. |
| [Finding](#finding) | [Exact criterion](../../claims/Yin_C_F0593_v1.md#statement) | Restriction to exact tuples with the same free realization. |
| [Finding](#finding) | [Free support](../../claims/Yin_C_F0593_v1.md#argument) | Compactness from bounded auxiliary input laws. |
| [Finding](#finding) | [Comparison and examples](../../claims/Yin_C_F0593_v1.md#transfer) | Convex excess functions and cyclic sharpness examples at fixed laws. |
| [Finding](#finding) | [Mixture](../../claims/Yin_C_F0593_v1.md#mixture) | Weights and probability bounds adapted to atoms. |
| [Finding](#finding) | [Sample tails](../../claims/Yin_C_F0393_v1.md#paths) | First power for each fixed-law input. |
| [Finding](#finding) | [Mean tails](../../claims/Yin_C_F0393_v1.md#mean) | Second power in mean for each input. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Uniform disk bounds after subtracting the scalar log moment. |
| [Finding](#finding) | [Polynomial lower bounds](../../claims/Yin_C_F0588_v1.md#arrays) | Scalar-line condition and fixed-law sharpness statement used by the cyclic examples. |
| [Finding](#finding) | [Word realization](../../claims/Yin_C_F0394_v1.md#planar) | Everywhere invertible auxiliary blocks for the cyclic polynomial. |
