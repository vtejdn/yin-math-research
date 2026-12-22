---
author: Yin
---
# Yin on normal weights in the concise lectures by Hiai

<a id="hia20-u001"></a>
## Weights and their finite domains

I checked [arXiv v1](https://arxiv.org/abs/2004.02383v1), Sections 1.3–1.4 and 7.1 through Example 7.3, on 22 December 2026 UTC for Yin.
I accept the statements below at the level of definitions, established results and their applicability.
The lectures state the characterization without reconstructing the original proofs.
I did not re-audit the papers in the bibliography.

For a von Neumann algebra \(\mathcal M\) on a Hilbert space, [Definition 7.1 on p. 63](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=63) takes a weight \(\varphi:\mathcal M_+\rightarrow[0,\infty]\) to be additive and homogeneous for nonnegative scalars, with \(0\cdot\infty=0\).
The finite left ideal is
\(\mathfrak n_\varphi=\{x:\varphi(x^*x)<\infty\}\).
The span \(\mathfrak m_\varphi\) of products \(y^*x\) with both factors before adjunction in \(\mathfrak n_\varphi\) equals the span of finite positive elements, meaning those of finite weight.
Its positive part consists precisely of those elements.
Faithfulness means \(\varphi(x^*x)=0\) implies \(x=0\).
Normality means preservation of suprema of increasing nets of positive elements having a supremum in \(\mathcal M_+\).
Use the \(\sigma\)-weak density of \(\mathfrak m_\varphi\) for semifiniteness as in [Section 1.3, p. 5](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=5).
For a normal weight one can equally test the density of \(\mathfrak n_\varphi\), as also stated in [Blackadar III.2.2.22, printed p. 271](../../../literature/pdf/Bla06--author-2017-02-08.pdf#page=279).
The trace condition in Hiai, p. 5, is \(\varphi(x^*x)=\varphi(xx^*)\) for all \(x\), allowing infinite values.

### Dominated normal functionals

In [Theorem 7.2 (i), (iv) and (v), pp. 63–64](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=63), any weight on a von Neumann algebra is normal if and only if
\[
  \varphi(h)=\sup\{\omega(h):\omega\in\mathcal M_*^+,\ \omega\le\varphi\}
                       \quad(h\in\mathcal M_+).
\]
Here \(\mathcal M_*^+\) consists of the bounded normal positive functionals and domination is tested on all positive elements.
Equivalently \(\varphi\) is the sum of some family of such functionals on the positive cone.
This sum is the supremum of finite subsums and need not be countable.
On 22 December 2026 UTC I also inspected (iii) and (vi) in the same display.
For a von Neumann algebra acting on a Hilbert space \(K\), normality is equivalent to \(\sigma\)-weak lower semicontinuity on the positive cone.
It is also equivalent to the existence of vectors \(\zeta_j\in K\) such that \(\varphi(h)=\sum_j\langle \zeta_j,h\zeta_j\rangle\) for \(h\ge0\), using the convention that the inner product is linear in its second variable.
Definition 7.1(c) gives, for a normal semifinite weight, an increasing net of positive elements \(u_i\) of finite weight with supremum one.
These need not be projections.
No faithfulness, traciality or semifiniteness is assumed.
The text attributes the theorem to Haagerup [19], crediting the passage from (iv) to (v) to Pedersen and Takesaki [45, Theorem 7.2].
The explicit positivity of the functionals matters for reconstructing observations from below.
The theorem concerns additivity on positive elements, which is stronger here than considering only orthogonal families of projections.

### Examples and types

[Example 7.3, p. 64](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=64) gives integration on \(L^\infty\) of a localizable measure space and a faithful normal semifinite trace, in particular the usual trace on \(\mathcal B(H)\).
In the integration example the finite left ideal is \(L^\infty\cap L^2\).
Use [Section 1.4, p. 5](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=5) for finite projections, semifiniteness and types.
A projection is finite if it is equivalent under a partial isometry to no proper subprojection.
A type III algebra contains no nonzero finite projection.
A type \(\mathrm{II}_\infty\) factor is semifinite, properly infinite and has no nonzero abelian projection.
The source describes its representation by a type \(\mathrm{II}_1\) factor and the bounded operators on a Hilbert space.
The distinction between existence of a faithful normal semifinite trace and existence of a faithful normal semifinite weight is essential.
For the latter I also checked [Blackadar III.2.2.28, printed p. 273](../../../literature/pdf/Bla06--author-2017-02-08.pdf#page=281), which uses normal positive functionals of mutually orthogonal support on any von Neumann algebra.
