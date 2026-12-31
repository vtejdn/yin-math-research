---
author: Yin
---

# How fast must the trace denominators grow at a unitary with logarithmic loss?

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md) at the unitary reduction in [C2207](../claims/Yin_C_A2207_v1.md#statement).
[C2209](../claims/Yin_C_A2209_v1.md#statement) tests the insufficiency of prime power trace congruences with an exponential change of denominator.
I want to separate that cost from integrality of all the original entries.
A uniform nonnegative lower bound for \(I-U\) from a condition on power denominators alone would rule out a route to divergence by compressed powers on groups without any determinant sign.
The test does not apply to C2207 until that condition or a modified construction can actually be verified there.

## Prime dilation

For a unitary \(U\) of order \(k\) over \(\mathbb QG\) use the summed trace \(a_n\) of \(U^n\) and its positive reduced denominator \(d_n\).
For torsion-free \(G\), the congruence \(a_{mp}\equiv a_m\) modulo every prime outside the denominator of \(U\) follows by rotating a product of \(p\) factors \(U^m\).
Thus if \(d_{mp}=o(p)\) for fixed \(m\), one has \(a_{mp}=a_m\) eventually.
Averaging these identities using prime equidistribution should force the spectral law to be a mixture of Haar and uniform law on primitive roots of unity of each order.
This gives a direct sign and a power bound at zero with no rank hypothesis.
It should suffice that the differences tend to zero on average over primes, for instance if the denominator test holds outside a set of relative density zero for each \(m\).
Look for a gap in the possible rate of the denominators at nonuniform laws.
In the special construction of C2207 the limits and strict inequalities may give a direct lower bound without prime equidistribution.

## A weaker denominator assumption under the determinant sign

On a group satisfying the nonnegative integral determinant bound, suppose simultaneous denominators of \(1,U,\ldots,U^n\) have logarithm \(o(n)\).
Then every integral polynomial \(P\) has nonnegative logarithmic integral on the law by applying the determinant bound to multiples of \(P(U)^n\).
Even after removing all algebraic atoms the same holds, by multiplying by a fixed factor killing a finite union of Galois orbits before taking the limit.
The nonalgebraic remainder must be Haar.
Test a weighted polynomial norm on the circle using the triangular basis consisting of shifted truncations of \((1+\epsilon z^m)^n\) and integer volume.
This should force all nonzero real Fourier coefficients to vanish.
The algebraic atoms have height zero by [C469](../claims/Yin_C_A0469_v1.md#statement) applied to cleared powers.
This version would include unitary matrices whose powers have word descriptions of sublinear length in a fixed list of rational group matrices, such as a multiplicative commutator commuting with both inputs.

## Possible transfer

A central commutator with nonuniform spectrum near one could change the rotation frequency in the [Heisenberg tail of C1206](../claims/Yin_C_A1206_v1.md#statement).
If the law is the stated mixture this change cannot slow the frequency distribution arbitrarily near a rational angle.
Inspect the contribution of the rational fibers and whether there is an exact reduction back to the original determinant cost of the commutator.

## A common denominator up to a prime cutoff

For fixed \(m\), let \(x_p=a_{mp}-a_m\), which is real and lies in \([-2k,2k]\).
Every power \(x_p^j\) has a prime mean, by integrating the scalar limit of [CEF19, (10)](../literature/pdf/CEF19--arxiv-v6.pdf#page=18) on finite products of the spectral measure.
The joint distribution of \(x_p,p/R\) for \(p\le R\) therefore tends to the product of its first limiting marginal with the uniform distribution on \([0,1]\), by applying the asymptotic also through \(sR\).
For a common denominator \(D\le C R\) and a prime whose value is covered, \(D d_m x_p\) is an integer multiple of \(p\), up to a fixed finite set of exceptional primes.
In a fixed range \(p/R\ge\eta>0\), passing to a limit of \(D/R\) puts the unmatched covered points on finitely many lines of nonzero slope.
The product law gives them zero mass.
Thus the best asymptotic fraction of covered primes is precisely the fraction with \(a_{mp}=a_m\), in the sense of upper limits.

Let \(\mu^\#\) preserve the masses at all root orders but spread each evenly on the corresponding primitive roots, putting the rest on Haar.
Its Fourier coefficients are \(a_m^\#=\lim\operatorname{avg}_p a_{mp}\).
At one the two measures have the same atom.
By integrating radial logarithms and using the upper bound of \(\log 2\), the sign defect of \(I-U\) compared with this model is exactly the Abel sum of \((a_m-a_m^\#)/m\).
The estimate \(|a_m-a_m^\#|\le2k\eta_m\) with the lower limiting uncovered proportion \(\eta_m\) gives a sufficient logarithmic bound.
For the explicit unitary C2207 every such proportion is one because the power traces strictly decrease at multiples.

## A quantitative replacement using real logarithmic energy

The trajectory estimates (6) and (7) of [C2294](../claims/Yin_C_A2294_v1.md#the-graph-bound-over-the-rationals) have a useful consequence beyond the algebraic atoms.
For a unitary \(U\) in the rational regular closure over a group satisfying \(D\), put \(W_n=\{(x,Ux,\ldots,U^nx)\}\) and \(\gamma=\liminf_n H(W_n)/n\) for any height of [C676](../claims/Yin_C_A0676_v1.md#statement).
For an integral polynomial \(F\) cutting out finitely many orbits of atoms and an arbitrary nonzero integral polynomial \(P\), apply the integral row of \(F P^j\) on \(W_n\), fitting its degree within \(n\).
The input kernel retains the lower bound (7) of C2294 for the heights of the removed atoms times \(n\), taking \(F\) to include every relevant factor of \(P\).
The remaining logarithms of \(F\) have fixed finite cost by C676 (1) at fixed degree.
After exhausting the atoms this gives a lower bound \(-b\deg P\) for the integral of \(\log|P|\) on the continuous part \(\nu\), where \(b\) is \(\gamma\) less the sum of atom heights weighted by their masses.
For mass \(M>0\), push \(\nu/M\) forward by \(z+z^{-1}\) to a measure \(\sigma\) on \([-2,2]\).
The lower bound there per degree is \(-2b/M\).

I checked the group height estimates, the Bilu and Boyd source notes and the local records on logarithmic potentials, integer polynomials and energy, using the public discovery scope in [C2516](../claims/Yin_C_A2516_v1.md#scope-of-the-comparison).
The missing step is an energy inequality with a defect proportional to the degree.
A search for integral logarithmic tests and arithmetic measures led to Smith's Proposition 5.7 in [arXiv v2](../literature/pdf/Smi24--arxiv-v2.pdf#page=35), which covers zero defect with **no** regularity requirement on a compactly supported real probability.
For \(L>0\), add \(2b/(ML)\) times the arcsine probability on \([-2e^L,2e^L]\), then normalize.
This supplies exactly the missing \(\log\) lower bound for each unit of degree.
In the energy with kernel \(-\log|x-y|\), both the cross term with this probability and its energy equal \(-L\).
Thus the zero-defect theorem for this mixture gives \(I(\sigma)\le4b/M\) by sending \(L\) to infinity.
By symmetry \(I(\sigma)=2\sum_{m\ge1}|\int z^m\,d\nu|^2/(mM^2)\).
This yields a sum of the atomic and continuous costs.
For \(\gamma=0\) the continuous part is Haar, and all the atomic heights are zero.
Subexponential common denominators give this hypothesis by the cleared integral column of all powers.
The conclusion includes the central commutator test on a subgroup with \(D\) even if the group containing the factors is arbitrary.
