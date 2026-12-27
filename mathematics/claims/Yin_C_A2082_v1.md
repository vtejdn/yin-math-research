---
author: Yin
---

# An obstruction at the upper spectral edge to computing kernel dimension by a localized index

A delegated researcher for Yin on 27 December 2026 UTC tested the following comparison for [A0001 v1](../tasks/Yin_T_A0001_v1.md#contract).
It may depend on the whole input matrix.
The comparison need only preserve one scalar spectral measure at each site.
It need not intertwine the generators, act by a permutation or come from a group representation.
The test uses ordinary finite rank at the input, so it avoids extending a functional continuously from finite-rank commutator sums to trace class as in the [obstruction in S99](../strategies/Yin_S_A0099.md#central-obstruction-and-key-open-points).
It would produce an integer directly, without first finding a [row on abelian cosets](Yin_C_A2067_v1.md#the-row-equation), imposing the [intersection conditions for descent](Yin_C_A2077_v1.md#decision-reviewed-crossing-directions), or assuming the [opposite rank residue](Yin_C_A2079_v1.md#consequences-in-the-original-group) needed there for rationality.

The calculation below rules out this comparison with localized differences even for a matrix obtained from **any** nonzero input by preserving its actual kernel and its number of columns.
The obstruction is at the opposite end of the spectrum from the kernel.
On the very same matrices we can realize the required differences of all positive power traces by finite-rank changes without localization.
With infinite amplification and a positive kernel trace, we can even arrange a coisometry with the prescribed missing site, while the index gives the wrong answer.
The two tests leave open an index construction preserving the individual site measures with sufficiently nonlocal differences.

## Statement

### Which index would suffice?

Use left convolution and put \(\mathrm t=\operatorname{Tr}_n\otimes\tau\), the sum of the regular traces on the matrix diagonal.
Let \(W\ge0\) be an \(n\)-square matrix over the complex group ring and \(d=\mathrm t(\pi_{\ker W})\).
Let \(S_+,S_-\) be nonempty finite or countable direct sums of copies of \(W\), possibly with different multiplicities.
In the source, let \(E_j\) be the rank \(n\) projection at one site in one copy, using all sites in all copies, and distinguish one \(E_0\).
Use \(\operatorname{Tr}\) for the usual trace on the bounded operators of the source Hilbert space, on trace-class inputs.

Seek a coisometry \(U\) from source to target with \(U^*U=I-E_0\) such that
\[
 K=S_+-U^*S_-U\ \text{has finite ordinary rank},\qquad
 \operatorname{Tr}\big(E_j U^* f(S_-)U E_j\big)=\mathrm t(f(W))
              \quad (j\ne0)                                           \tag{1}
\]
for every polynomial \(f\).
For a nontrivial finitely generated free group take the [tree construction of Connes](../audits/literature/Con94/Yin_U001.md#tree-module-representations-and-domains) with its zero-action summand omitted from the target.
The map sends each nonroot vertex to the final edge on the path from the root and kills the root.
The edge orbits are regular copies.
Moving the root changes only the assignments on the finite path between the roots, so the first condition holds with finite site support for each finite sum of translations.
The second follows at each nonroot vertex by regularity.
Compare [L97, Proposition 4](../ledger/Yin_L_A0097_v1.md#normal-fredholm-module-integrality).
Here we ask for (1) only at \(W\) and deduce the needed finite rank at its possibly gapless kernel.

Indeed set \(\widetilde S=U^*S_-U\), \(P_\pm=\pi_{\ker S_\pm}\).
The intersection of the two kernels of \(S_+,\widetilde S\) has finite codimension in each, by restricting \(K\) to each kernel.
Their projection difference consequently has finite rank and integer trace by subtracting the common intersection.
Since \(\pi_{\ker\widetilde S}=E_0+U^*P_-U\), the same holds for \(P_+-U^*P_-U\).
With \(M>\|W\|\), apply (1) to \((1-x/M)^l\) and pass to the strong limit separately in each finite block.
All nonroot block traces of that difference vanish, giving
\[
             \operatorname{Tr}(P_+-U^*P_-U)=d\in\mathbb Z .             \tag{2}
\]
At positive powers we only need the weaker consequence
\[
        \operatorname{Tr}(S_+^k-\widetilde S^k)=q\,\mathrm t(W^k)
                              \qquad(k\ge1),                          \tag{3}
\]
where \(q=1\) for (1).
The differences are finite rank by telescoping.
We will exclude (3) for every fixed real \(q\ne0\) with the localization specified below, even allowing \(\widetilde S\) to be an arbitrary bounded finite-rank perturbation.

### A change preserving the entire kernel

Start with any nonzero \(A\in M_{m,n}(\mathbb C G)\) as in the Task, restricting to the finitely generated subgroup of its coefficients.
Put \(X=A^*A\), choose a coordinate column \(e_i\) with \(Xe_i\ne0\), and use
\[
 H=G*\langle s\rangle,\qquad J=H*\langle u\rangle,\qquad
 \Gamma=J\times\langle v\rangle
\]
with new infinite cyclic groups.
All these groups are torsion-free, since positive powers of cyclically reduced free product words of length at least two stay reduced and nonempty.
For a positive integer \(N\) and \(\lambda>0\) define
\[
 \begin{split}
 y&=Xe_i(1+s),\qquad C=\left(\frac{2+u+u^{-1}}4\right)^N,\\
 T&=X+\lambda yCy^*,\qquad L=\frac{2+v+v^{-1}}4,\qquad W=LT .
 \end{split}                                                         \tag{4}
\]
Here \(C,L\) are positive contractions.
Since \(T\ge X\) and \(y^*\) kills \(\ker X\), these operators \(T,X\) have the same kernel.
The commuting factor \(L\) is injective by Fourier transformation, so the kernel projection of \(W\) is the original one extended to \(\Gamma\).
This preserves its trace by the decomposition into right cosets.
In particular a hypothetical failure of smallest total matrix size among all torsion-free groups stays of smallest size, because such a failure is square by [C892](Yin_C_A0892_v1.md#the-size-of-the-witness).
We do not preserve a secondary minimum in the number of terms.

For \(g\in J\) write \(\ell(g)\) for its reduced syllable length in \(H*\langle u\rangle\), counting each nonidentity factor element as one.
For any amplification on \(\Gamma\) let
\[
  \|\zeta\|_{[h]}^2=
    \sum_{g\in J,\ m\in\mathbb Z}
       (1+\ell(g)+|m|)^{2h}\|\zeta(g,v^m)\|^2,                      \tag{5}
\]
including coordinates and copies in the fiber norm.
There is no cost for word length inside a single syllable.

**Obstruction.**
One can choose \(N\) and then \(\lambda\) in (4) so that if \(K=S_+-\widetilde S\) has finite rank \(R\) and both its range and the range of its adjoint consist of vectors with finite norm (5) for \(h=4R+10\), then (3) is impossible.
In particular any finite site support fails.
A finite-rank operator of finite propagation for a word metric on \(\Gamma\) has this localization too.
Indeed one can choose a basis for its range among its columns, each supported on finitely many group sites, and likewise for the adjoint.
Vectors obtained from finite support by finitely many group-ring matrices and bounded inverses of invertible group-ring matrices also have every norm in (5).
For a boundedly invertible matrix \(D\) the expansion of \((D^*D)^{-1}D^*\) in powers of \(I-D^*D/M\), \(M>\|D\|^2\), has exponentially decaying norms and linearly growing propagation.
Finite compositions retain an exponentially summable expansion by total degree.

The same obstruction applies in a two-generator torsion-free group with only trivial finite-dimensional linear representations by [C561, part 1](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) and [R506](../audits/reviews/Yin_R_A0506_v1.md#the-group-and-the-two-free-lists).
Embed \(\Gamma\) there and count its right cosets as extra copies.
The weight in (5) is relative to chosen coset representatives, without any assertion about the ambient word metric for vectors of infinite support.
Finite site support in the overgroup always suffices for (5).
The matrix can still be supported on the embedded subgroup.

The mechanism is related to the [lattice calculation in L16](../ledger/Yin_L_A0016_v1.md#boundary-residues-and-failure-of-an-algebraic-cavity-repair).
There a logarithmic singularity excludes a finite product of algebraic factors.
Here the factors themselves may contain logarithms.
The determinant of a rank \(R\) change limits their degree to \(R\), while (3) forces arbitrarily high degrees.
We first create a regular square root at the top of \(T\) regardless of the initial law of \(X\).

Without localization we construct a finite-rank change for which the new operator is positive and satisfies (3) at \(q=1\).
When \(0<d<n\) the changed operator can be taken to be the indicated compression by a coisometry missing the chosen site after infinite amplification, with \(\operatorname{Tr}(P_+-U^*P_-U)=n\) instead of \(d\).
The site equalities in (1) are not asserted in this construction.

## Argument

### The upper edge after one free perturbation

Write \(\tau\) for the scalar regular trace where the group is clear.
For small \(p\ge0\) put \(B_p=(I-pX)^{-1}\), \(h_p=y^*B_p y\), \(k_p=y^*B_p^2y\).
The positive element \(h_0\in\mathcal N(H)\) is nonconstant.
Indeed the coefficient at \(s\) of \((1+s^{-1})e_i^*X^2e_i(1+s)\) is \(\tau(e_i^*X^2e_i)>0\) by free product normal form.
This nonconstancy persists near zero.

For a nonzero positive element \(D\) of a group von Neumann algebra set
\[
 \psi_D(a)=\tau((1-aD)^{-1})-1,\qquad 0\le a<\|D\|^{-1}.
\]
Write \(a=a(w,p)\), \(b=b(w)\) for the positive solutions of
\(\psi_{h_p}(a)=\psi_C(b)=w\) near \(w=0\).
The first is analytic on a common neighborhood for small \(p\), since \(\tau(h_0)>0\).
The second exists for all \(w>0\), since the integral of \((1-b\cos^{2N}(\theta/2))^{-1}\) diverges as \(b\uparrow1\) by the quadratic maximum at zero.
We use
\[
       F(w,p)=\frac{1+w}{w}a(w,p)b(w),\qquad \lambda p=F(w,p).      \tag{6}
\]
The product formula here is motivated by the [multiplication rule for the S-transform](../audits/literature/HM13b/readme.md#yin).
We verify the positive branch and the needed operator expansion directly.

### Choosing a simple maximum

Put
\[
 f(w,p)=-\partial_w\log\!\left(\frac{(1+w)a(w,p)}{w}\right),
 \qquad g(w)=b'(w)/b(w).
\]
The inverse Taylor series gives
\(f(0,p)=\tau(h_p^2)/\tau(h_p)^2-1\).
Thus on a small rectangle \(0\le p\le p_0,\ 0\le w\le\delta\), we have \(f\ge\beta>0\) and \(|\partial_w f|\le M_0\).
Take \(p_0\|X\|<1\) and shrink \(\delta\) so \(\beta/\delta>M_0\).

For \(m_j=\tau(C^j)\) and \(D_b=\sum_{j\ge1}j m_j b^j\) we have
\[
 g=1/D_b,\qquad
 g'=-\frac{\sum_{j\ge1}j^2 m_j b^j}{D_b^3}\le -g/w .
\]
This follows by Cauchy–Schwarz with \(\sum m_j b^j=w\).
As \(w\downarrow0\), \(g\) diverges.
For \(w=\delta\) fixed, \(g\) tends to zero as \(N\) increases.
Indeed every \(m_j\) tends to zero by dominated convergence on the circle, so the mass \(\delta\) of the terms \(m_j b^j\) escapes every finite list, forcing \(D_b\) to infinity.
Fix \(N\) large enough for \(g(\delta)<\beta\).
Now \(\partial_w\log F=g-f\) crosses zero exactly once at fixed \(p\), since at every zero its derivative is strictly negative.

With this \(N\), \(F\) is analytic up to \(w=0\) with \(F(0,p)=0\) and \(F_w(0,p)>0\).
For sufficiently large \(\lambda\), (6) defines \(p=p(w)\) on \([0,\delta]\) inside the rectangle.
Indeed \(\lambda p-F(w,p)\) is strictly increasing in \(p\) and has opposite weak signs at the two ends.
As \(p'=F_w/(\lambda-F_p)\), the same crossing holds on this curve.
At any critical point \(p'=0\), so the total derivative of \(g-f\) there is still strictly negative.
Write \(w_*\) for the unique simple maximum of \(p(w)\), and let \(p_*=p(w_*)=1/c\).
On the increasing part of the curve, \(z=1/p\) runs from infinity down to \(c>\|X\|\).
At \(z=c+r^2\), \(r\ge0\), the inverse \(w\) is real analytic in \(r\) near zero with negative derivative there.
Indeed \(1/p(w)-c\) factors as \((w_*-w)^2\) times a positive analytic unit, so one can invert its signed square root.

### The reduced words in the inverse

Use \(h=h_p\) in this calculation and set
\[
 U_1=\frac{(1-ah)^{-1}}{1+w}-1,\qquad
 U_2=\frac{(1-bC)^{-1}}{1+w}-1,\qquad \gamma=\frac{1+w}{w}.
\]
These two centered elements belong to the separate free factors.
Multiplying out using (6) gives
\[
  (1-ah)(1-\gamma U_1U_2)(1-bC)=\frac{1-\lambda p h C}{1+w}.         \tag{7}
\]
For \(D_a=a\psi_h'(a)\), \(D_b=b\psi_C'(b)\), \(Z=w(1+w)\), direct squaring gives
\[
 \|U_1\|_2^2=\frac{D_a-Z}{(1+w)^2},\qquad
 \|U_2\|_2^2=\frac{D_b-Z}{(1+w)^2},\qquad
 \partial_w\log F=\frac1{D_a}+\frac1{D_b}-\frac1Z .
\]
Consequently \(\gamma^2\|U_1\|_2^2\|U_2\|_2^2=(D_a-Z)(D_b-Z)/Z^2\) is strictly less than one before the maximum, and equals one at the maximum.

For clarity, multiplication by a centered element \(U\) of one free factor on reduced words has three parts.
On words starting in the other factor or at the empty word it creates a syllable, with norm \(\|U\|_2\).
On words starting in its own factor it removes the first syllable with norm at most \(\|U\|_2\), by the adjoint creation formula, or preserves the first factor with norm at most \(\|U\|\), by compression.
See the [decomposition in C7 v9 and its reference to RX06](Yin_C_A0007_v9.md#a-norm-estimate-with-explicit-constants).
For a product of \(l\) alternating centered elements, reading from the right, one can first remove syllables, then preserve at most one, then only create.
There are at most \(2l+1\) such terms.
If the factors have \(L^2\)-norm one and operator norm at most \(M_1\), the product norm is bounded by \((2l+1)\max(1,M_1)\).
This reasoning uses the group free product on the original Hilbert space and is unchanged by amplification.

For \(z>c\), the product estimate gives norm convergence of the series below by summing a linear factor times a geometric sequence.
Substituting in (7) and multiplying the second formula by \(z-T\) on either side give
\[
 \begin{split}
 (1-\lambda p h C)^{-1}
   &=\frac{(1-bC)^{-1}}{1+w}
      \sum_{j\ge0}(\gamma U_1U_2)^j (1-ah)^{-1},\\
 (z-T)^{-1}
   &=p B_p+\lambda p^2 B_p y C (1-\lambda p h C)^{-1} y^* B_p .
 \end{split}                                                         \tag{8}
\]
Projecting the Fourier series of \(C(1-\lambda p h C)^{-1}\) onto \(H\) kills all terms with \(j\ge1\).
They retain a centered syllable from \(\langle u\rangle\) after expanding the two outside factors into their scalar and centered parts.
For \(j=0\) the projection is \(w(1-ah)^{-1}/(b(1+w))\).
Taking the summed trace in (8) and using (6) therefore gives
\[
 \mathrm t((z-T)^{-1})
   =p\,\mathrm t(B_p)+p a\,\tau\big(k_p(1-ah)^{-1}\big).              \tag{9}
\]
At \(z=c+r^2\) this is analytic in \(r\) near zero, with strictly negative linear coefficient \(\kappa\).
Indeed \(dp/dr=0\) there at zero, while the \(w\) derivative of the second term at fixed \(p\) is \(p a_w\tau(k_p(1-ah)^{-2})>0\) by positivity, faithfulness and \(y\ne0\).
The derivative of the inverse branch \(w(r)\) is negative.
Thus \(\|T\|=c\), since (8) excludes larger spectrum and the nonzero linear term excludes analyticity in \(z\) at \(c\).

### Resolvents between localized vectors

Fix the integer \(R\ge0\), put \(D=2R+2\), \(b_0=2D+2\), and use \(h=b_0+4=4R+10\) for the exponent in (5).
For a pair of vectors \(\xi,\eta\) satisfying (5) let \(\xi_\theta,\eta_\theta\) be their Fourier transforms in the last cyclic variable.
We claim that
\[
  \mathcal G(r,\theta)=
    \big\langle \eta_\theta,
       ((c+r^2-T)^{-1}\otimes I)\xi_\theta\big\rangle               \tag{10}
\]
extends with \(b_0\) continuous derivatives to \(r=0\) from above, using inner products linear in the second variable.
The extra identity denotes the multiplicity space.

First, the \(a\)-th derivative in \(r\) of the \(j\)-th summand in the second term of (8), including the exterior factors, has operator norm \(O_a((1+j)^{a+1})\) uniformly for small \(r\ge0\).
To see this, write the power as
\[
 (\gamma\|U_1\|_2\|U_2\|_2)^j
     \left(\frac{U_1}{\|U_1\|_2}\frac{U_2}{\|U_2\|_2}\right)^j .
\]
The scalar base is at most one, the two normalizing norms are bounded away from zero by nonconstancy, and all factors are analytic in \(r\).
Differentiating a fixed number of times affects at most that many normalized letters, with bounded operator norms and \(L^2\)-norms and still zero traces.
The preceding count of reduced word terms thus costs \(O_a(1+j)\), besides the \(O_a((1+j)^a)\) choices in differentiation.
The exterior factors and their derivatives have bounded norms.

For \(j\ge1\) every differentiated term has Fourier support of syllable length at least \(2j-1\).
Indeed the centered alternating word begins in \(H\) and ends in \(\langle u\rangle\).
The factor immediately to its left in (8) belongs to \(\langle u\rangle\), with a further \(H\)-factor on the outside, and the factor on the right belongs to \(H\).
Here and below membership of an operator in a factor means membership in its group von Neumann algebra.
If the cyclic factor on the left contributes its scalar part, the remaining \(H\)-factor might cancel the first syllable.
It can remove at most that one syllable.
In particular between vectors both supported at lengths \(<j\) the matrix coefficient vanishes, by the length bound \(2j-2\) for their relative positions.

By Cauchy–Schwarz in the Fourier index \(m\), the \(b\)-th \(\theta\) derivative of either vector in (10) has uniformly bounded norm weighted by \((1+\ell)^{h-b-1}\), for \(0\le b\le b_0\).
Indeed \(\sum_m(1+|m|)^{-2}<\infty\) and
\((1+|m|)^{b+1}(1+\ell)^{h-b-1}\le(1+\ell+|m|)^h\).
This also gives continuous derivatives by uniform convergence.
At least one vector must be restricted to lengths \(\ge j\) to contribute.
The mixed derivatives of the \(j\)-th coefficient in (10) with \(a+b\le b_0\) are therefore \(O((1+j)^{a+b+2-h})\), summable uniformly.
This proves the claim without asserting a bounded resolvent at the edge.

### Integrating in the last variable

Set \(x=z-c>0\).
Each matrix coefficient \(\langle\eta,(c+x-S_+)^{-1}\xi\rangle\) with these weights has an expansion
\[
          \sum_{l=0}^{D} A_l x^l
             +\sum_{l=1}^{D} B_l x^l\log x+o(x^D).                   \tag{11}
\]
Indeed \(L(\theta)=\cos^2(\theta/2)\).
Away from a fixed small neighborhood of zero the integrated resolvent is analytic near \(x=0\) by the uniform upper spectral bound \(L(\theta)c<c\) there.
Near zero put \(t=\sqrt c\sin(\theta/2)\).
Since \((c+x)/L(\theta)-c=(x+t^2)/L(\theta)\), the remaining integral on a symmetric interval is
\[
  \int_{-\epsilon}^{\epsilon} F_0(\sqrt{x+t^2},t)\,dt,\qquad
  F_0(v_0,t)=
   \frac{\mathcal G(v_0/\sqrt{L(\theta)},\theta)}
        {\pi\sqrt c\,L(\theta)^{3/2}},\qquad
       \theta=2\arcsin(t/\sqrt c).                                   \tag{12}
\]
The Jacobian and the factor \(L(\theta)^{-1}\) in the resolvent account for the denominator.

Take the Taylor polynomial of \(F_0\) at zero of total degree \(2D+1\).
The \(i\)-th derivative in \(v_0\) of the remainder for \(i\le D\) is \(O((v_0+|t|)^{2D+2-i})\) by (10).
After substitution, its \(l\)-th derivative in \(x\) is \(O((x+t^2)^{D+1-l})\) for \(l\le D\), by applying \((2v_0)^{-1}\partial_{v_0}\) successively.
Hence the integrated remainder is \(C^D\) up to zero by dominated convergence and gives an ordinary Taylor expansion there.
Odd powers of \(t\) integrate to zero, and even powers of \(v_0\) give polynomials.
For odd powers write \(t^2=v_0^2-x\) and use
\[
 \begin{split}
 J_l(x)&=\int_{-\epsilon}^{\epsilon}(x+t^2)^{l+1/2}\,dt,\\
 (2l+2)J_l&=2\epsilon(x+\epsilon^2)^{l+1/2}+(2l+1)xJ_{l-1}
                                                        \quad(l\ge0),\\
 J_{-1}&=2\log(\epsilon+\sqrt{\epsilon^2+x})-\log x .
 \end{split}
\]
The middle line follows by integrating the derivative of \(t(x+t^2)^{l+1/2}\).
This proves (11).
For the summed group trace of the resolvent, take the \(n\) diagonal vectors at the identity of one copy.
By (9) the coefficient of \(v_0\) in (12) after summation is \(\kappa/(\pi\sqrt c)\).
Only this monomial contributes to \(x\log x\), through \(J_0\).
Thus the corresponding \(B_1\) is
\[
                         B_*=-\frac{\kappa}{2\pi\sqrt c}\ne0 .        \tag{13}
\]

### The determinant contradiction

Write \(K=Y Z^*\) with \(R\) columns on each side chosen from the ranges of \(K,K^*\) respectively by singular value decomposition.
For real \(z>c\) put
\[
               D_K(z)=\det\big(I_R+Z^*(z-S_+)^{-1}Y\big).
\]
If (3) holds, then
\[
             D_K(z)=\exp\big(-q\,\mathrm t\log(I-W/z)\big).           \tag{14}
\]
In fact near infinity the logarithmic derivative on the left is
\(\operatorname{Tr}((z-\widetilde S)^{-1}-(z-S_+)^{-1})\).
This follows from the finite matrix derivative of the determinant and the inverse formula for \(z-\widetilde S=z-S_++YZ^*\).
The difference of the two Neumann series converges in trace norm there, by the telescoping bound \(k\|K\|_1\max(\|S_+\|,\|\widetilde S\|)^{k-1}\) on the power differences.
Now apply (3) and integrate with both sides of (14) tending to one.
Both sides of (14) are real analytic on \(z>c\), whether or not \(\widetilde S\) has spectrum on this interval.

By (11) the determinant on the left at \(c+x\) has through order \(D\) only powers of \(\log x\) of degree at most \(R\), with \(o(x^D)\) remainder since every entry is bounded there.
The derivative of the exponent on the right is
\[
               -q\big(\mathrm t((z-W)^{-1})-n/z\big).
\]
It has finite limit at \(c\) by (11), and (13) gives the first logarithmic term of the exponent as \(-q B_* x^2\log x/2\).
Every term of the exponent through order \(D\) has logarithmic degree at most one.
On exponentiating, the coefficient of \(x^{2R+2}(\log x)^{R+1}\) is the positive limiting value of the exponential times
\[
                         \frac{(-q B_*/2)^{R+1}}{(R+1)!}\ne0 .
\]
There is no other contribution of this degree because each logarithm costs at least two powers of \(x\).
These finite expansions are unique by taking the smallest nonzero power of \(x\) and then its highest power of \(\log x\).
This contradicts (14) and proves the obstruction.

### Why the power traces alone admit a finite-rank realization

We now keep \(W\) in (4), with its full upper spectral edge \(c\), and drop (5).
We will obtain (3) for \(q=1\) and a positive \(\widetilde S\), using at first a change of rank \(n\).
When \(0<d<n\), we will also obtain a coisometry missing one specified site after stabilization and an additional finite-rank change.
Its index in (2) will be \(n\) although the target trace is \(d\).
Consequently (3) cannot replace the separate site equalities in (1).

Let \(\mu\) be the spectral probability of \(W\) for \(\mathrm t/n\).
It is a mixture of the laws of \(t\cos^2(\theta/2)\), with uniform angle and \(t\) distributed as the spectral probability of \(T\).
The mass at zero is \(d/n\).
For \(t>0\) the conditional density is
\[
          \frac{\mathbf 1_{(0,t)}(x)}{\pi\sqrt{x(t-x)}} .
\]
Thus on \((0,c)\) the measure is equivalent to Lebesgue measure, since every neighborhood of \(c=\|T\|\) has positive mass for the law of \(T\) by faithfulness.
Also, for each \(\epsilon>0\), intervals of length \(\delta\) inside \([\epsilon,\infty)\) have \(\mu\)-mass \(O_\epsilon(\sqrt\delta)\), by integrating the displayed density.

### One scalar compression of a resolvent

Set
\[
       D_0(z)=\exp\left(-\int\log(1-t/z)\,d\mu(t)\right),
                                  \qquad z\notin[0,c],                \tag{15}
\]
with logarithm real for real \(z>c\) and continued from infinity.
There is a finite positive measure \(\sigma\) on \([0,c]\) with
\[
        D_0(z)=1+\int\frac{d\sigma(t)}{z-t},\qquad
        \sigma\ll\mu,\qquad \int t^{-1}\,d\sigma(t)=1 .               \tag{16}
\]
The first identity is the case of parameter one of the Cifarelli–Regazzini identity for Dirichlet means, also called the Markov–Krein identity.
In [Jam05, electronic reprint p. 2, (1)–(2)](../literature/pdf/Jam05.pdf#page=2) take \(\theta=1,\ H=\mu,\ g(t)=t\) and use the argument \(-1/z\) for \(z<0\).
The bounded interval gives (1) there, and for the law \(\nu\) of the mean the transform in (2) is \(\int z/(z-t)\,d\nu(t)\), giving \(d\sigma(t)=t\,d\nu(t)\).
Here is a direct proof for this input.
First approximate \(\mu\) weakly by finitely supported probabilities on \([0,c]\) with at least two distinct atoms.
For such a probability of weights \(\alpha_j\) at distinct \(t_j\), (15) is \(z\prod_j(z-t_j)^{-\alpha_j}\) in the upper half-plane with principal branches.
Its upper boundary value on \(0<x<c\) away from atoms has argument \(-\pi\sum_{t_j>x}\alpha_j\).
Integrating the Cauchy formula for \(D_0-1\) around the cut thus gives (16)'s first identity with density \(-\pi^{-1}\operatorname{Im}D_0(x+i0)\ge0\).
Indeed the two banks have conjugate boundary values, every shrinking circle at an atom contributes \(O(r^{1-\alpha_j})\), and the function vanishes at infinity after subtracting one.
The mass is the first moment of the discrete probability by the coefficient at infinity.
Compactness gives a weak limit along a subsequence and the kernels off \([0,c]\) pass to the limit, proving the first identity.

At \(z=-a\) with \(a\downarrow0\), (15) tends to zero since \(\mu((0,c])>0\).
Thus monotone convergence in the first identity gives \(\int t^{-1}\,d\sigma=1\), excluding mass at zero.
On every compact positive interval \(D_0(x+ib)\) and its reciprocal are uniformly bounded for \(0<b<1\).
Indeed
\[
       \log |D_0(z)|=\log|z|-\int\log|z-t|\,d\mu(t)
\]
and the negative part of the integral is bounded by the interval estimate above, summing on dyadic scales around \(x\).
The bounded imaginary part of (16) gives \(\sigma([x-b,x+b])=O(b)\) there by the Poisson kernel lower bound \(1/(2b)\).
This proves absolute continuity away from zero, including absence of an atom at \(c\), and hence \(\sigma\ll\mu\).

Take \(S=W^{\oplus n}\) and the unit vector \(\Omega\) with \(j\)-th copy \(\delta_e e_j/\sqrt n\).
Its spectral measure is \(\mu\), so
\(\xi=\sqrt{d\sigma/d\mu}(S)\Omega\) exists by finiteness of \(\sigma\) and has spectral measure \(\sigma\).
With \(S'=S-\xi\xi^*\), (16) says
\[
    1+\langle \xi,(z-S)^{-1}\xi\rangle=D_0(z),\qquad S'\ge0 .          \tag{17}
\]
The inequality follows from \(\|S^{-1/2}\xi\|=1\) on \((\ker S)^\perp\) by Cauchy–Schwarz.
The rank-one determinant in (17) gives the power differences \(\int t^k\,d\mu(t)\) by the same expansion as in (14).
Taking \(n\) copies of the pair yields exactly (3) at \(q=1\).

### The kernel and the coisometry

Suppose \(0<d<n\).
We have
\[
 \int t^{-2}\,d\sigma(t)
   =\lim_{a\downarrow0}\frac{D_0(-a)}a
   =\lim_{a\downarrow0}\exp\left(-\int\log(a+t)\,d\mu(t)\right)
   =\infty .
\]
The first equality uses \(\int t^{-1}\,d\sigma=1\) and monotone convergence applied to \(1/(t(a+t))\).
The last uses the positive atom at zero and the bounded upper end.
Consequently \(\xi\notin\operatorname{ran} S\).
Any \(S'\)-kernel vector has \(S\)-image in \(\operatorname{ran} S\cap\mathbb C\xi=\{0\}\).
Conversely \(\xi\perp\ker S\), proving \(\ker S'=\ker S\).

The cyclic subspace of \(\xi\) is the same for \(S\) and \(S'\), by the rank-one formula in both directions.
On this subspace the spectral measure at \(\xi\) for \(S'\) has transform
\[
        \langle \xi,(z-S')^{-1}\xi\rangle
             =\frac{D_0(z)-1}{D_0(z)}
\]
by multiplying the rank-one inverse formula, as in the [scalar perturbation calculation of CGK09, Appendix A](../audits/literature/CGK09/readme.md#unaudited-discovery-overview).
This measure is absolutely continuous away from zero by the reciprocal bound and the same Poisson estimate.
It is supported in \([0,c]\) by \(0\le S'\le S\), and has no mass at zero by equality of the kernels.
It is therefore absolutely continuous with respect to \(\mu\).
By the cyclic spectral representation, multiplication by the square root of the density embeds this restriction of \(S'\) as a reducing summand of \(S\) on the cyclic space of \(\Omega\).
On the orthogonal complement of the cyclic space of \(\xi\) the two operators coincide.

Choose \(S_+\) to be countably many copies of \(S\) and change \(n\) of these to \(S'\), giving \(S_0\).
The power differences still satisfy (3), and the two kernels coincide.
Moreover \(S_0\) is unitarily equivalent to \(S_+\).
Indeed each changed copy splits into two summands each equivalent to a reducing summand of \(S\).
Absorb each extra summand into a separate infinite list of unchanged copies by shifting the corresponding summands along that list.
The common kernel is infinite dimensional since \(d>0\).

Choose a rank \(n\) projection \(E\) in this kernel.
Removing \(E\) from \(S_0\) still gives an operator unitarily equivalent to \(S_+\) by an identification on the infinite kernel.
Let \(V\) be a unitary equal to the identity off \(\operatorname{ran}E+\operatorname{ran}E_0\) taking \(E_0\) to \(E\) by conjugation.
Set \(\widetilde S=V^* S_0 V\), and take \(S_-=S_+\).
The preceding equivalence gives a coisometry \(U\) with \(U^*U=I-E_0\) and \(U^*S_-U=\widetilde S\).
Conjugation by \(V\) adds a finite-rank difference of trace zero to each power and to the kernel projection, by cyclicity applied to terms containing \(V-I\).
Thus (3) persists but
\[
            \operatorname{Tr}(P_+-U^*P_-U)
             =\operatorname{Tr}(P_+-\pi_{\ker\widetilde S})+n=n .
\]
The nonroot traces in (1) cannot all be correct.
For a torsion-free calibration with \(0<d<n\), take \(A=(1,0)\), for which \(n=2,\ d=1\) in this construction.

### What remains open

This excludes a proof by finding (1) for every positive matrix with finite propagation of the difference, even with arbitrarily many copies, and more generally with the rank-dependent moment bound (5).
The obstruction applies to the whole kernel of (4), even under the premise of a globally least-size fractional failure.
It uses neither an abelian cover of the input nor rationality of the kernel projection.
It leaves the integrality of that kernel completely open.

A reason to return to this comparison would be a construction from the actual finite pencil that permits the long tails forced here and controls the individual site traces through the limit to the kernel.
For example, take \(M>\|W\|\), \(f_l(x)=(1-x/M)^l\), and retain (3) at \(q=1\) with the coisometry and finite-rank difference as above.
Write
\[
 a_j(l)=\operatorname{Tr}\big(E_j(f_l(S_+)-U^*f_l(S_-)U)E_j\big).
\]
Then \(\sum_{j\ne0}a_j(l)=0\) for each \(l\).
Indeed the total is \(\mathrm t(f_l(W))\) by (3) and \(\operatorname{Tr}(I-U^*U)=n\) for the constant term, and the distinguished block alone supplies that total.
Thus \(\sum_{j\ne0}\sup_l|a_j(l)|<\infty\) would give (2) by dominated convergence.
The coisometry just constructed rules out obtaining such domination from the power traces and finite rank alone.
A comparison made only at the kernel, or after a different choice of matrix with that kernel, is outside the exclusion.

## Current assessment

[Selected decision](#decision-reviewed-localized-index)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:38 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Index from exact site measures, preservation of the kernel and column count, obstruction (3) at the moments (5), two-generator transfer, realizability of the power traces without localization and the limit test. |
| argument | [Argument](#argument) | Full calculation through (17), including (2), both ends of the spectrum, uniform differentiated series, logarithmic degree, construction of the measure, positive perturbation, stabilization and kernel index. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Minimal fractional inputs are square, used only for the size assertion. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Part 1 for the torsion-free two-generator overgroup with no nontrivial linear representations. |
| support | [Con94 U001](../audits/literature/Con94/Yin_U001.md#tree-module-representations-and-domains) | Tree construction for the free group example, checked directly. |
| support | [L97](../ledger/Yin_L_A0097_v1.md#normal-fredholm-module-integrality) | Comparison with the normal Fredholm module criterion. |
| support | [R506](../audits/reviews/Yin_R_A0506_v1.md#the-group-and-the-two-free-lists) | Review coverage of the embedding and representation assertions. |
| support | [L16](../ledger/Yin_L_A0016_v1.md#boundary-residues-and-failure-of-an-algebraic-cavity-repair) | Comparison with the lattice calculation. |
| support | [HM13b](../audits/literature/HM13b/readme.md#yin) | Motivation for (6), verified here. |
| support | [C7 v9](Yin_C_A0007_v9.md#a-norm-estimate-with-explicit-constants) | Reduced word norm argument and attribution, with the three cases checked here. |
| support | [CGK09](../audits/literature/CGK09/readme.md#unaudited-discovery-overview) | Background on the scalar resolvent formula, proved directly here. |

### Decision reviewed-localized-index

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:47 |
| status | proved |
| reason | I accept the site criterion, the exclusion for the matrices preserving the original kernel and the counterexample to using the power traces alone. I added the Jam05 attribution checked in R2049 for the first formula in (16), without changing the proof. A comparison outside the localization bound is still open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Index from exact site measures, preservation of the kernel and column count, obstruction (3) at the moments (5), two-generator transfer, realizability of the power traces without localization and the limit test. |
| argument | [Argument](#argument) | Full calculation through (17), including (2), both ends of the spectrum, uniform differentiated series, logarithmic degree, construction of the measure, positive perturbation, stabilization and kernel index. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Minimal fractional inputs are square, used only for the size assertion. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Part 1 for the torsion-free two-generator overgroup with no nontrivial linear representations. |
| support | [Con94 U001](../audits/literature/Con94/Yin_U001.md#tree-module-representations-and-domains) | Tree construction for the free group example, checked directly. |
| support | [L97](../ledger/Yin_L_A0097_v1.md#normal-fredholm-module-integrality) | Comparison with the normal Fredholm module criterion. |
| support | [R506](../audits/reviews/Yin_R_A0506_v1.md#the-group-and-the-two-free-lists) | Review coverage of the embedding and representation assertions. |
| support | [L16](../ledger/Yin_L_A0016_v1.md#boundary-residues-and-failure-of-an-algebraic-cavity-repair) | Comparison with the lattice calculation. |
| support | [HM13b](../audits/literature/HM13b/readme.md#yin) | Motivation for (6), verified here. |
| support | [C7 v9](Yin_C_A0007_v9.md#a-norm-estimate-with-explicit-constants) | Reduced word norm argument and attribution, with the three cases checked here. |
| support | [CGK09](../audits/literature/CGK09/readme.md#unaudited-discovery-overview) | Background on the scalar resolvent formula, proved directly here. |
| support | [Jam05](../literature/pdf/Jam05.pdf#page=2) | Electronic reprint p. 2, (1)–(2), for attribution of the first formula of (16) with parameter one. The proof here is independent. |
| review | [R2049](../audits/reviews/Yin_R_A2049_v1.md#finding) | Independent review of all assertions, including the edge differentiability and the rank-one realizations, both dependencies and the Jam05 attribution. |
