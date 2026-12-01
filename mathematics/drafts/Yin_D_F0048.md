---
author: Yin
---

# Bounded entry laws and diagonal resampling for Hermitian Wigner pencils

The [isolated Dyson branch for the two critical product shifts](../claims/Yin_C_F0356_v4.md#weak-law) extends to [all prescribed real energies](../claims/Yin_C_F0356_v5.md#decision-all-real-energies-reviewed) under the blockwise scalar drift, scalar sum of squares and positive diagonal sign difference.
The remaining question here is how those two uses of the sign law change for a bounded, possibly complex upper law and a general bounded diagonal law.

<a id="scalar-square-edge"></a>
## Positive differences in the support of the diagonal law

On each common reducing channel block retain \(A_0=aI\), \(\sum A_j^2=vI\), \(v>0\).
Take the strict upper entries from arbitrary fixed bounded centered real or complex laws of variance one and the diagonals from fixed bounded centered real laws, with the original independence conditions.
Write \(\mu\) for the joint law of the unscaled physical diagonal tuple.
The proposed replacement for a positive sign difference is a pair \(x^-,x^+\in\operatorname{supp}\mu\) on this block with \(\sum_j(x_j^+-x_j^-)A_j>0\).
The pair can depend on the block.
Shrink disjoint neighborhoods \(O_\pm\) of the two support points so that all pairs of endpoints in them give a difference between \(cI\) and \(CI\) for fixed \(C\ge c>0\).
Set \(q=\min(\mu(O_-),\mu(O_+))>0\).
Write the diagonal law as the sum of the two restrictions \(q\,\mu(\cdot\mid O_\pm)\) and the residual positive measure of mass \(1-2q\).
Independently at each site, mark it active with probability \(2q\).
For an active site pre-sample both endpoints from the two conditional laws and choose between them by an independent fair sign.
At an inactive site draw the normalized residual law, omitting this case when \(2q=1\).
This represents the original one-size distribution exactly.

On an irreducible block the support difference also excludes eigenvalue \(-v\) of the variance map: an eigenmatrix would anticommute with every \(A_j\), hence with that positive difference.
Thus the [edge-isolation and interior-root calculation](../claims/Yin_C_F0356_v5.md#dyson-roots) still applies.
For a Schur row, its fresh independent variables are the whole raw complex entries or their conjugates as prescribed by reflection.
Each contributes \(\mathbb E|\xi|^2=1\) on the diagonal of the conditional quadratic form.
Bounded independent centered variables give \(C\sqrt p\) times the coefficient \(\ell^2\) norm for a scalar linear form, by applying the bounded exponential-moment inequality separately to real and imaginary parts.
For the off-diagonal quadratic terms use the random splitting in the [physical block estimate](../claims/Yin_C_F0356_v4.md#weak-law).
The centered squared-modulus terms are now an independent bounded linear sum with the diagonal coefficients and satisfy the same \(Cp\) Hilbert--Schmidt bound.
Together these estimates give the conditional row error required in the [general block proof](../claims/Yin_C_F0356_v5.md#weak-law), without separating the real and imaginary parts into fictitious independent entries.

In the diagonal flow, condition on the number of active sites and the number carrying their plus endpoint as in the [two-count construction](../claims/Yin_C_F0356_v2.md#argument).
Permuting a uniform active set and revealing these counts reproduces the law of each state conditioned on those counts, also after averaging over the two independent endpoint draws.
The random-matrix guard at a central state must be obtained by this average; conditioning a local law on a particular set of endpoint values would require a separate argument.
The matrix with all physical diagonal noise removed is independent of every active/minus indicator.
Those indicators are independent Bernoulli variables of parameter \(q\), so a fixed fraction of the restricted projector remains on the minus sites with arbitrary polynomial failure by the [matrix sampling argument](../claims/Yin_C_F0356_v2.md#negative-sites), using the centered Bernoulli selectors or independent symmetrization.
For a deterministic state in the central range use the same polynomial cost of conditioning on the counts before taking a union over states.
Since each realized flip is between \(cD_i/\sqrt N\) and \(CD_i/\sqrt N\), with \(D_i\) the site projection, the lower subspace mass and the positive inertia-drop trace bound use these deterministic bounds in place of a fixed flip matrix.
For the upper trace estimate this comparison holds before averaging over the uniformly selected remaining sites, even after pre-sampling endpoint values.
This gives a candidate extension of the \(N^{-3}\) floor and the ordinary determinant limsup at all real energies on these blocks.
The Bernoulli projection and conditional sampling steps still need to be written in full and inspected together before adoption.
If every diagonal is constant, no pair of support points has positive difference and this argument leaves the case open.

<a id="ehr25-fullness"></a>
## The covariance hypothesis in the correlated cusp local law

Theorem 2.8 of Erdős, Henheik and Riabov, *Cusp Universality for Correlated Random Matrices*, assumes their fullness condition, Assumption 2.4, equation (2.9).
For a real symmetric random matrix \(H\) of dimension \(n\), that hypothesis requires a fixed \(c>0\) such that
\[
 n\,\mathbb E\big|\operatorname{Tr}((H-\mathbb EH)T)\big|^2
 \ge c\,\operatorname{Tr}(T^2)
\]
for every deterministic real symmetric \(T\), with the ordinary matrix trace on both sides.
The numbering and hypothesis agree in the [published article](https://link.springer.com/article/10.1007/s00220-025-05417-z) and the [authors' arXiv v2](https://arxiv.org/html/2410.06813v2#S2.A4).

For either [critical pencil](../claims/Yin_C_F0356_v4.md#statement) take \(n=2N\) and \(T=(E_{12}+E_{21})\otimes I_N\) with two-dimensional channel matrix units.
In the channel decomposition \(H-\mathbb EH\) is block diagonal, so \((H-\mathbb EH)T\) has zero diagonal blocks and its trace vanishes for every realization.
On the other hand \(T^2=I_{2N}\), so \(\operatorname{Tr}(T^2)=2N\).
The optimal local law in Theorem 2.8 therefore cannot be applied directly to these pencils.
The [bounded-block estimate for these two shifts](../claims/Yin_C_F0356_v4.md#weak-law) uses the isolated zero-height Dyson solution and the original independent physical rows.
