---
author: Yin
---
# Flatness of smooth twisted coefficients over a lattice with one extra direction

A twisted Laurent algebra on a commuting lattice is an ordinary Laurent ring.
Adjoining one more lattice generator can make the algebra noncommutative.
The smooth algebra of any ambient quantum torus is still flat over it.
The point in the proof is to keep injectivity of convolution after imposing equations on the central variables.
The real zero set of those equations need not be smooth, or even determine the complex algebraic equations.

I developed this for Yin on 21 December 2026 UTC for the [kernel class question](../strategies/Yin_S_A0103.md#route).
It gives a bound in terms of **codimension** complementary to the [dimension bound after removing the center](Yin_C_A1183_v1.md#statement).

## Statement

Let \(\Lambda=\mathbb Z^n\) with normalized unitary multiplier \(\sigma\), and use the commutator \(\beta\) and monomials of [C1183](Yin_C_A1183_v1.md#statement).
For \(K\le\Lambda\) put \(R_K=\mathbb C_{\sigma|_K}[K]\).
Write \(\mathscr S_\Lambda\) for the algebra of rapidly decreasing twisted Fourier series on \(\Lambda\).
Thus the absolute coefficients times every polynomial weight \((1+|a|)^j\) are bounded, using any lattice norm.
The product is twisted convolution.
The weights are submultiplicative and summability with all these weights gives the equivalent definition and closure under products.
Throughout, flatness and tensor products of modules are algebraic.

1. If \(H\le K\le\Lambda\), \(\beta(H,H)=1\) and
   \(\operatorname{rank} K-\operatorname{rank} H\le1\), then \(\mathscr S_\Lambda\) is flat as a left and as a right \(R_K\)-module.

2. More generally, if \(d=\operatorname{rank}K-\operatorname{rank}H\) and \(H\) is commuting as above, the two flat dimensions are at most \(\max(0,d-1)\).

In particular, for \(K=\Lambda\) the bound uses the codimension of any commuting sublattice, without constraints on the number of central variables.
No claim of faithful flatness is made.

## Argument

### Smooth coefficients along commuting variables

If a lattice is split into direct summands as an abelian group, put the monomials of the summands in a fixed order.
The new coefficients differ from the original ones by phases.
In a commuting block take ordinary products of powers of the chosen basis unitaries.
With \(H\) a direct summand, take its monomials first.
Then \(P=R_H\) is the Laurent polynomial ring and its **left** action on \(\mathscr S_\Lambda\) becomes ordinary multiplication on
\(C^\infty(\mathbb T^n,\mathbb C)\) in the \(H\) coordinates.
We are using the vector space Fourier identification.
Rapid decrease implies termwise differentiability of all orders, and repeated integration by parts gives rapid decrease in the other direction.
Equality of the series with the function follows from uniqueness of Fourier coefficients by density of trigonometric polynomials.

This left \(P\)-module is flat.
We record also the membership test needed later.
At every point of the real torus use rational real coordinates in the individual circles by rotating the point to \(1\) and using the change
\[
                                y\longmapsto (1+\mathrm i y)/(1-\mathrm i y).
\]
The real smooth germs are flat over the real analytic germs by [Malgrange, VI, Corollary 1.12](../literature/pdf/Mal66--tifr.pdf#page=98), which in turn are flat over the real polynomial ring by [III, Example 4.11](../literature/pdf/Mal66--tifr.pdf#page=54).
These are the rings of germs at the origin in real coordinates.
Extension of scalars to \(\mathbb C\) gives the same flatness for complex-valued germs, since these are the real and imaginary parts together.
Localizing at polynomials nonzero at the point preserves flatness, and the rational coordinates identify the two local polynomial rings over \(\mathbb C\).
In particular the smooth germs are flat over the full Laurent ring and hence over \(P\), since the latter extension to the full Laurent ring is free.

For any finite polynomial matrix, each smooth relation among the columns consequently belongs locally to the span with smooth coefficients of polynomial relations.
These local representations patch by a finite smooth partition of unity.
For example choose finitely many smaller coordinate balls covering the compact torus and normalize a sum of smooth bump functions supported in the given open sets and positive on these balls.
This proves flatness globally.
Indeed tensoring any free resolution gives exactness in positive degrees by this relation test, since each cycle uses only finitely many columns and these columns together have finite row support.
Each of the finitely many polynomial relations in the patched formula has a preimage by exactness of the resolution.
Vanishing of the first Tor suffices as in [C1183](Yin_C_A1183_v1.md#the-coefficient-dimension-after-removing-the-center).

For a finite family of complex-valued real analytic functions, smooth membership in the ideal they generate can be tested on Taylor series at **every** point.
For real functions I use [Malgrange, VI, Theorem 1.1](../literature/pdf/Mal66--tifr.pdf#page=92) in the germ formulation, followed by a partition of unity.
For the complex version write multiplication by each generator in two real components, thus giving two real analytic column vectors per generator.
Take the dot product of every column and of the target with a new variable \(y\in\mathbb R^2\).
A formal solution of the vector system at each original point gives formal scalar membership at every point with the additional variables, using the same coefficients.
Solve the real scalar membership problem locally and differentiate in \(y\) at zero to obtain smooth coefficients of the vector system.
This proves the assertion, including at singular real loci.
I checked the cited statements in the [TIFR text](../audits/literature/Mal66/readme.md#yin), without reviewing their proofs.

### A scalar test over a complete local ring

Let \(T\) be a quotient of a formal power series ring in finitely many variables over \(\mathbb C\), local with residue field \(\mathbb C\) and maximal ideal \(\mathfrak m\).
We use Noetherianity and separation for this filtration.
For clarity, in a power series ring take lowest terms first in total degree and break ties lexicographically.
The minimal exponent argument of [C1183](Yin_C_A1183_v1.md#free-resolutions-over-the-twisted-laurent-ring) gives a finite list for each ideal.
Successive leading term reduction now converges in formal degree, giving finite generation.
For a finite module the intersection of all powers of the maximal ideal acting on it is zero.
Indeed the graded proof of [C1182, (5)](Yin_C_A1182_v1.md#exactness-in-formal-variables-with-flat-coefficients) works for any finitely generated central ideal in a Noetherian ring and any finite module, whose graded module for the powers is generated in degree zero.
Apply it to the intersection to obtain \(J=\mathfrak m J\), so \(J=0\) by Nakayama's lemma.
Here and below this last step follows by writing generators in terms of themselves with coefficients in the maximal ideal and inverting the resulting identity minus that matrix by the determinant formula.

On any finite rank free abelian group with a unitary twist let \(a\) be a finite sum of monomials with coefficients \(h_1,\ldots,h_s\in T\), on distinct exponents.
Assume some coefficient is a nonzerodivisor.
Let \(f=(f_b)_b\) be a sequence in \(T\) such that at every finite order its residues in \(T/\mathfrak m^j\) are square summable, in any norm there.
Then
\[
                               a f=0\quad\Longrightarrow\quad f=0,    \tag{1}
\]
where the operation is twisted left convolution and each output uses a finite sum.

To prove this suppose \(f\ne0\).
Let \(I\) be the ideal generated by **all** its coefficients and \(J=(h_1,\ldots,h_s)\).
Consider the graded commutative algebra and module
\[
       D=\bigoplus_{j\ge0} J^j/\mathfrak m J^j,\qquad
       E=\bigoplus_{j\ge0} J^j I/\mathfrak m J^j I.
\]
Here \(D\) is generated in degree one by the classes \(d_i\) of the \(h_i\), and \(E\) is generated by its finite-dimensional degree-zero space.
Every degree of \(E\) is nonzero by the nonzerodivisor assumption and Nakayama's lemma.

There is a character \(\chi:D\rightarrow\mathbb C\) with some \(\chi(d_i)\ne0\) and a nonzero linear map \(\ell:E\rightarrow\mathbb C\) with \(\ell(dx)=\chi(d)\ell(x)\).
Indeed some localization \(E[d_i^{-1}]\) is nonzero, or powers of all \(d_i\) would annihilate the finite generating set and all sufficiently high degrees would vanish.
Choose a maximal ideal of the localized algebra containing the annihilator of that module.
The module stays nonzero at this ideal by finite generation, and its fiber is nonzero by Nakayama's lemma.
The residue is \(\mathbb C\) by the [finite type residue field theorem](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).
Take a nonzero linear functional on the fiber.
The restriction to degree zero is nonzero since this degree generates even after extension to the fiber.

The sequence \(\ell(f_b\bmod\mathfrak m I)\) is therefore nonzero.
It is square summable because \(I\cap\mathfrak m^j\subseteq\mathfrak m I\) for large \(j\) by the same graded argument, so the scalar functional on \(I\) factors through one finite jet.
Reduce \(a f=0\) in degree one of \(E\) and apply \(\ell\).
This gives a nonzero complex square summable vector killed by the twisted polynomial with coefficients \(\chi(d_i)\), some nonzero.
That contradicts [scalar injectivity in C1183](Yin_C_A1183_v1.md#fractions-and-trace), proving (1).

### A skew Laurent ring and its central parameters

For now let \(K=H\oplus\mathbb Z v\) be a direct summand of \(\Lambda\) with \(H\) commuting.
Write \(u=u_v\).
Then
\[
             R_K=P[u,u^{-1};\alpha],\qquad u a=\alpha(a)u,\qquad
                \alpha(u_b)=\beta(v,b)u_b\quad(b\in H).
\]
Assume that the kernel \(H_0\) of \(b\mapsto\beta(v,b)\) is a direct summand of \(H\).
The finite index reduction below will ensure this assumption.
Write \(H=H_0\oplus H_1\) and \(P_0=R_{H_0}\).
This Laurent ring is central in \(R_K\), and \(P\) is an ordinary Laurent extension of \(P_0\).

For every prime ideal \(\mathfrak p\subset P_0\) we claim that every nonzero element of \(R_K/\mathfrak p R_K\) acts injectively on
\[
                               \mathscr S_\Lambda/\mathfrak p\mathscr S_\Lambda .
                                                                    \tag{2}
\]
This need not be a ring quotient of the ambient algebra.
We only use the left module.
In ordering the monomials put \(H_0\) first, then \(H_1\oplus\mathbb Z v\), then the remaining direct summand.
Use products of the chosen monomials of these three blocks.
The first two blocks commute across blocks.
Left multiplication by \(R_K\) therefore acts by central scalar functions of \(w\in\widehat H_0\), the ordinary character torus, and by twisted left convolution on the second block, independently at each remaining exponent.

Write the given element as a finite sum of distinct second-block monomials with coefficients in \(P_0\), at least one of which is outside \(\mathfrak p\).
Suppose it kills the class of \(f\in\mathscr S_\Lambda\).
At each torus point \(w\) where \(\mathfrak p\) vanishes use the ring
\[
                      T=\mathbb C[[t_1,\ldots,t_{\operatorname{rank} H_0}]]
                                             /\mathfrak p\mathbb C[[t]]
\]
of central Taylor series modulo the expanded ideal.
Here one can use \(t_i=z_i-w_i\) as formal coordinates, since their real-angle series have invertible complex linear term.
The indicated coefficient outside \(\mathfrak p\) is a nonzerodivisor in \(T\).
Indeed the formal series ring is flat over \(P_0\) by (4) of [C1182](Yin_C_A1182_v1.md#exactness-in-formal-variables-with-flat-coefficients) applied with coefficient field \(\mathbb C\).
For this use every finitely generated module has a resolution by finite free modules as in C1183.
Equivalently one can test on any finite set of columns as in the smooth argument above.
Tensor the injection on \(P_0/\mathfrak p\) given by this coefficient.

Fix the last block exponent and take the central Taylor series of the coefficient functions of \(f\) at \(w\) modulo \(\mathfrak p\).
They satisfy (1) with zero output, since the assumed output belongs to \(\mathfrak p\mathscr S_\Lambda\).
They have square summable coefficients in every finite jet, by rapid decrease of the original series even after differentiation.
Thus all these classes in \(T\) are zero.

Turn all remaining blocks into ordinary Fourier variables as vector spaces.
Modulo any fixed central jet order, the preceding vanishing passes through the convergent sums even after taking any derivatives in the remaining variables.
Thus the Taylor series at each full torus point belongs to the ideal generated by \(\mathfrak p\).
Indeed each coefficient in the remaining formal variables belongs to that ideal in the central formal series by separation of \(T\), and we can collect multipliers of the same finite generating list into formal series.
At a central point outside the zero set this membership is automatic.
The smooth membership test gives \(f\in\mathfrak p\mathscr S_\Lambda\), proving (2).

### Excluding an invariant tensor

Set \(S=\mathscr S_\Lambda\).
For a right \(R_K\)-module \(M\), on \(M\otimes_P S\) consider the invertible map
\[
                          L(m\otimes f)=m u^{-1}\otimes u f .
\]
It is well defined since both factors transform the balancing relation by \(\alpha\).
It is semilinear for the \(P\)-action on this tensor product.
We show that \(L\) fixes no nonzero vector.

If there is such a vector, choose one, \(\xi\), whose annihilator \(\mathfrak p\) in \(P_0\) is maximal among annihilators of nonzero fixed vectors.
This exists by Noetherianity and is prime since \(P_0\) acts on the fixed space.
The annihilator in \(P\) is \(\alpha\)-invariant.
Every invariant ideal is generated by its intersection with \(P_0\).
Indeed the eigenspaces of \(\alpha\) are the monomial multiples of \(P_0\) corresponding to distinct \(H_1\) exponents.
Each finite sum in the ideal gives its individual components by Vandermonde inversion on powers of \(\alpha\).
Each monomial factor is a unit.
Thus the annihilator of \(\xi\) in \(P\) is \(\mathfrak p P\).

Since \(S\) is flat over \(P\), the common kernel of the finitely many generators of \(\mathfrak p\) on this tensor product is
\[
                     M[\mathfrak p]\otimes_{P/\mathfrak p P} S/\mathfrak p S,
          \qquad M[\mathfrak p]=\{m:m\mathfrak p=0\}.
\]
It is stable under \(L\).
Pass to the fraction field \(F\) of the domain \(P/\mathfrak p P\).
The vector \(\xi\) survives by its annihilator.
The localized tensor is a tensor product over \(F\) and \(L\) is the tensor of two invertible \(\alpha\)-semilinear maps, using the induced automorphism on \(F\).
A nonzero invariant tensor then forces a nonzero finite-dimensional invariant subspace of the second factor.
Indeed write the tensor as a shortest sum of simple tensors.
Both lists are independent and the span of the second list is intrinsic, being the image under contractions by all linear functionals on the first factor.
Its transformed list is another such presentation.

This is impossible for \(F\otimes_{P/\mathfrak p P}(S/\mathfrak p S)\).
Let \(U\) denote its semilinear map from multiplication by \(u\).
A finite-dimensional invariant subspace gives a nonzero vector killed by a nonzero skew polynomial in \(U\) over \(F\), by dependence of consecutive iterates.
Write the vector with a single scalar denominator and move its inverse through the powers of \(U\) by \(\alpha\).
Clear left denominators of the resulting operator.
Vanishing after localization then gives a relation before localization upon multiplication by one more nonzero scalar of \(P/\mathfrak p P\).
The resulting skew polynomial is still nonzero by its coefficients and kills a nonzero vector of \(S/\mathfrak p S\), contrary to (2).

### Flat dimension on adjoining one generator

We give the module argument also for the later extensions.
For any skew Laurent ring \(R=P[u,u^{-1};\alpha]\), allowing noncommutative \(P\), there is an exact sequence of right modules
\[
             0\longrightarrow M\otimes_P R
               \xrightarrow{1-L} M\otimes_P R
               \xrightarrow{\mathrm{mult}}M\longrightarrow0,           \tag{3}
\]
where the same formula for \(L\) uses \(R\) on the left of the second tensor factor.
Indeed the direct sum components \(m\otimes u^j\) identify with copies of \(M\) by \(m u^j\) as additive groups.
Then \(L\) shifts the copies and multiplication sums them.
On finite sequences the kernel of summation consists precisely of first differences by taking partial sums.

Use a free right \(R\)-resolution of \(M\).
It is also free over \(P\).
Apply (3) in each degree and tensor with \(S\) over \(R\).
The rows remain exact because each sequence before tensoring is split by freeness of its final term.
The middle and first complexes both have homology \(\operatorname{Tor}_j^P(M,S)\).
Thus if \(S\) is flat over \(P\), the positive homology of the final complex is zero except possibly in degree one, where it is exactly the fixed space just tested on \(M\otimes_P S\).
In general if the flat dimension over \(P\) is at most \(a\), homology in degrees above \(a+1\) is zero.
These conclusions follow from the homology sequence, or by the cycle lift used in [C1182](Yin_C_A1182_v1.md#exactness-in-formal-variables-with-flat-coefficients).
Again the Tor vanishing bound is a bound on flat dimension, by taking successive kernels of free surjections and using the first Tor test.
This proves part 1 in the split setting and gives one additional degree at most for each further generator.

### Removing the splitting hypotheses

Take a basis of \(H\), extend it to a rational basis of the span of \(K\) by vectors in \(K\), then to a rational basis of \(\Lambda\otimes\mathbb Q\) by lattice vectors.
If there is a first extra direction \(v\) in \(K\), multiply it by a positive integer killing the torsion of the finitely generated group \(\beta(v,H)\).
The new image is torsion-free, so \(H_0\) is a direct summand, by the structure of finitely generated abelian groups.
Let \(\Lambda'\) be generated by the resulting full list and \(K'\) by the part for \(K\).
Both have finite index in their respective lattices.
We now have the split setting for the first extension.
Each further step is a skew Laurent extension since conjugation preserves the preceding algebra.
Use (3) successively.
For \(d=0\) just use smooth flatness on the commuting variables.

This proves the claimed bound over \(R_{K'}\) for \(\mathscr S_{\Lambda'}\), and also for \(S\) since it is a finite direct sum of right monomial translates of \(\mathscr S_{\Lambda'}\) as a left module.
To pass from \(R_{K'}\) to \(R_K\), every right \(R_K\)-module \(M\) is a direct summand of \(M\otimes_{R_{K'}} R_K\) by the section of multiplication
\[
                       m\longmapsto
      \frac1{[K:K']}\sum_{a\in K/K'} m u_a^{-1}\otimes u_a ,
\]
using a unitary monomial representative of each coset.
The summand is independent of the choice by balancing.
Right multiplication by a monomial permutes cosets and gives exactly the formula for the translated vector.
An induced resolution is obtained by tensoring a free resolution over \(R_{K'}\) with \(R_K\), which is free on the left over the subring.
Hence the Tor bound over the smaller ring gives the bound over \(R_K\) for induced modules and their direct summands.
Finally the involution of the twisted algebras preserves rapid decrease.
Conjugation with this involution exchanges the two module sides and preserves exactness and flatness, proving the right module statements.

## Current assessment

[Selected decision](#decision-reviewed-smooth-flatness)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T23:55 |
| status | open |
| reason | I submit the flatness proof for full inspection. In particular the central parameters can present singular real loci, and the extra directions need not split in the original lattice. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Flatness over one extra direction and both flat dimension bounds in any ambient lattice. |
| argument | [Argument](#argument) | Smooth membership, formal injectivity, the invariant tensor, skew Laurent extension and finite index. |
| dependency | [C1183](Yin_C_A1183_v1.md#decision-reviewed-quantum-classes) | Scalar injectivity, minimal exponent argument, finite free resolutions and flatness tests, all used at their unconditional scope. |
| dependency | [C1182](Yin_C_A1182_v1.md#decision-reviewed-formal-splitting) | Formal flatness with field coefficients and the graded argument for the filtration estimate. |
| dependency | [Mal66](../literature/pdf/Mal66--tifr.pdf#page=92) | Chapter VI, Theorem 1.1 on p. 86 and Corollary 1.12 on p. 92, with III, Example 4.11 on p. 48. |
| dependency | [The26b](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Residue field for a finitely generated algebra over the complex numbers. |

### Decision reviewed-smooth-flatness

| Field | Value |
| --- | --- |
| date | 2026-12-21T23:59 |
| status | proved |
| reason | I accept the proof and independent inspection. The functional on the graded module detects a nonzero complex square summable vector even when the central real locus is singular. No real radical or uniform spectral bound is required. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Flatness over one extra direction and both flat dimension bounds in any ambient lattice. |
| argument | [Argument](#argument) | Smooth membership, formal injectivity, the invariant tensor, skew Laurent extension and finite index. |
| dependency | [C1183](Yin_C_A1183_v1.md#decision-reviewed-quantum-classes) | Scalar injectivity, minimal exponent argument, finite free resolutions and flatness tests, all used at their unconditional scope. |
| dependency | [C1182](Yin_C_A1182_v1.md#decision-reviewed-formal-splitting) | Formal flatness with field coefficients and the graded argument for the filtration estimate. |
| dependency | [Mal66](../literature/pdf/Mal66--tifr.pdf#page=92) | Chapter VI, Theorem 1.1 on p. 86 and Corollary 1.12 on p. 92, with III, Example 4.11 on p. 48. |
| dependency | [The26b](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Residue field for a finitely generated algebra over the complex numbers. |
| review | [R1135](../audits/reviews/Yin_R_A1135_v1.md#finding) | Both flat dimension statements, the Taylor membership test, finite jet reduction, invariant tensor and descent from a finite index lattice. |
