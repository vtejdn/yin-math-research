---
author: Yin
---

# Divergence after adding one smooth dyadic coefficient with zero logarithmic determinant

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
[C2571](Yin_C_A2571_v1.md#statement) added one absolute value of a cyclic group polynomial on the diagonal.
Here the single coefficient is smooth with dyadic rational Fourier coefficients and all its conjugates commute.
Every polynomial matrix using it over the abelian normal subgroup has a power estimate at zero, even with complex group-ring coefficients.
The group action makes it possible to recover the projections of [C2620](Yin_C_A2620_v1.md#statement) while keeping that coefficient alone on the diagonal.

## Statement

There are a finitely generated torsion-free group \(\Gamma\), an abelian normal subgroup \(N\), a copy \(L=\mathbb Z^6\) in \(N\), a selfadjoint \(D\in\ell^1(L)\), and a selfadjoint \(A\in M_k(\mathbb Z\Gamma)\) for some \(k\ge1\) with the following simultaneous properties.
Use left convolution, regular trace \(\tau\) summed on matrix diagonals as \(\mathrm t\), positive singular count \(b_X(s)=\mathrm t\mathbf1_{(0,s]}(|X|)\) and the logarithmic integral \(\mathcal P\) omitting zero.

1. \(D\) is injective with \(\mathcal P(D)=0\).
   It has infinite support.
   For every rectangular polynomial matrix \(T\) over \(\mathbb C N\) in a commuting indeterminate, the trace rank of \(T(D)\) equals its ordinary generic rank over the fraction field of \((\mathbb C N)[t]\), and
   \[
                         b_{T(D)}(s)\le C_T s^{\gamma_T}\quad(0<s\le1)
                                                                         \tag{1}
   \]
   for some \(C_T<\infty,\ \gamma_T>0\).
   Thus all its negative logarithmic moments off zero are finite.
2. With \(l=1+\|m\|_\infty\) for the lattice coordinates \(m\in\mathbb Z^6\), \(\ell(l)=\log(e^{10}+l)\) and \(h(l)=\ell(l)(\log\ell(l))^2\), the Fourier coefficients satisfy
   \[
           2^{C l}D_m\in\mathbb Z,\qquad
           |D_m|\le C\exp(-c\sqrt{l/h(l)})                              \tag{2}
   \]
   for some positive integer \(C\) and \(c>0\).
   The group can be chosen so that for a word length from a finite generating set and some \(\eta>0\),
   \[
                   \sum_{g\in\Gamma}|D_g|\exp(\exp(\eta |g|))<\infty .
                                                                         \tag{3}
   \]
   Here coefficients outside \(L\) are zero.
   In particular the entire matrix below has dyadic rational coefficients and satisfies the same weighted summability entrywise.
3. \(Y=A+D I_k\) is injective and
   \[
         b_Y(e^{-t})\ge c_0 t^{-1+10^{-10}}\quad(t\text{ sufficiently large}),
                    \qquad\mathcal P_\Gamma(Y)=-\infty .                \tag{4}
   \]
   All group conjugates of \(D\) lie in the same abelian algebra.
   An actual quotient of two integral linear combinations of those conjugates is a projection of trace \(1/2\).
   Its denominator is injective with finite logarithm.
   Each auxiliary diagonal block used to obtain \(D I_k\) in the last step has logarithm zero.

Property (1) is for \(D\) and coefficients from \(N\).
It does not include adjoining the different conjugates as indeterminates.
The infinite support in (2) leaves the questions about the integral group ring open.

## Argument

### Operations on the lamps

Begin with the semidirect product in C2620 and use \(u,v\) for its two reference basis elements.
Add four independent basis elements \(u',v',z,z'\) fixed by its acting group, with identity action on the old basis by the new abelian factor.
Adjoin free generators to the acting group by free product, acting by the following signed permutations and fixing every unspecified basis element.

* Invert \(u\).
* Exchange \(u,v\).
* Exchange the ordered pairs \((u,v),(u',v')\).
* Exchange \(z,z'\).

Write the resulting acting group as \(K\), and the enlarged basis as \(I\).
Take
\[
       N=\mathbb Z[1/2]^{(I)},\qquad \Gamma=N\rtimes(K\times\mathbb Z)
\]
where the last generator acts by multiplication by two, commuting with the signed permutations.
These operations embed the group of C2620, so its regular laws persist by right coset decomposition.
The group is torsion-free by free product normal form and projection along torsion-free kernels.
It is finitely generated since \(K\) is finitely generated, the basis has finitely many orbits up to signs, and inverse dilations generate the dyadic fractions.
The six named elements generate \(L\).

Use \(f\) from [C2621](Yin_C_A2621_v1.md#statement), evaluated at commuting group unitaries by the identification of their torus with the Fourier variables.
With primes denoting the second pair of lamps, put
\[
        F=f(u,v),\quad F'=f(u',v'),\quad
        d=z+z^{-1}-z'-{z'}^{-1},\qquad D=dF/F'.                         \tag{5}
\]
Both \(F\) and \(F'\) are boundedly invertible and strictly positive.
The factor \(d=(z-z')(1-(zz')^{-1})\) is injective and has logarithm zero.
Indeed the absolute values of its two factors have the law of \(|1-w|\) for Haar \(w\) on the circle, whose mean logarithm is zero by the circle integral.
These logarithms are integrable also at the zero set since the sine has simple zeros.
The mean logarithms of \(F,F'\) cancel by their identical laws.
This gives the assertion for \(D\).

Use superscripts \(\iota,\pi,\sigma,\kappa\) for conjugation by the four added generators in the listed order.
In particular
\[
   D^\kappa=-D,\qquad D^\sigma=d F'/F,\qquad DD^\sigma=d^2 .
\]
Set \(U=D-D^\iota,\ V=U+U^\pi\).
With the notation of C2621 (2), \(U=d\delta/F'\) and \(V=d a/F'\).
Thus \(V\) is bounded injective with finite logarithm, and in the affiliated algebra
\[
                         V^{-1}U=r(u,v) .                               \tag{6}
\]
The right side is exactly the projection needed in C2620.
All conjugates here and under arbitrary elements of \(\Gamma\) lie in the abelian group von Neumann algebra of \(N\).

### Individual polynomial tests

Consider first a nonzero polynomial in one variable with Laurent polynomial coefficients in the six lamps and finitely many further independent integer lamps.
Evaluate its indeterminate at \(D\).
We show that this smooth function has no flat point.
Otherwise fix such a point and take the Taylor expansion in the angles other than the first pair around their values at that point.
Write the original polynomial as \(\sum_j p_j t^j\).
In the evaluated sum the coefficient of \(F^j\) is \(p_j(d/F')^j\), a Laurent polynomial in the first pair with smooth coefficients in the other variables.
At least one finite Taylor coefficient in the other variables is a nonzero Laurent polynomial in the first pair.
Indeed choose any nonzero \(p_j\) and a nonzero Laurent coefficient of it in these two variables, viewed as a function of the remaining ones.
This coefficient and \(d^j\) are nonzero analytic functions and hence have nonzero Taylor series at the fixed point.
Their series product is nonzero and \(1/(F')^j\) is a smooth unit there.
For such a Taylor index of the evaluated sum one obtains a nonzero polynomial in \(F\) with Laurent polynomial coefficients in its pair.
It would be flat at the first two angles, contrary to C2621 part 3.
Here terms of distinct polynomial degrees remain distinct before evaluating \(F\).

This proves a power bound for the scalar sublevels by the finite covering and divided difference argument of C2621.
It also proves \(D\) cannot be a finite sum in \(\mathbb C L\), by taking the indeterminate minus that sum.

For any finite list of labels in \(N\), take a common dyadic root of each involved basis element, including the six fixed ones.
The resulting finitely many roots are independent Haar coordinates.
For a nonzero polynomial with Laurent coefficients in the roots, multiply its transforms under all rotations of the roots fixing the original variables.
This is a nonzero polynomial in the indeterminate with Laurent coefficients in the original variables, by the integral domain property and invariance.
The evaluation of \(D\) is unchanged by all rotations, since it is a function of the original variables.
The sublevel through \(s\) of the initial evaluation is contained in the sublevel through \(C s\) of the product, since all other factors are bounded.
The product has the ordinary Haar law from the original variables, proving the scalar estimate in this generality.

Every finite list lies in such a Laurent algebra, so \(\mathbb C N\) is a domain.
For \(T\) of nonzero generic rank \(r\), take a nonzero \(r\)-minor.
It is nonzero almost everywhere after substitution by the scalar bound.
Larger minors vanish identically, proving the rank assertion by integrating ordinary ranks.
A positive singular value through \(s\) in a rank \(r\) fiber forces this minor to have magnitude at most \(\|T(D)\|^{r-1}s\), by the norm of the \(r\)-th exterior power.
Integrate the scalar sublevel bound, allowing \(r\) values per fiber.
Rank zero needs no estimate.
This proves (1).

### Decay in two metrics

The two pairs in \(F,F'\) use disjoint coordinates and \(d\) has four integral terms on the remaining ones.
Thus the coefficient estimate of C2621 (1) for both reciprocal functions gives (2) by multiplication and increasing the integer \(C\).
At large \(l\) a nonzero coefficient has at least one pair with maximal frequency, since the two last coordinates are bounded.
This also gives absolute summability and smoothness on the six-torus.

Include the six lamps and the dilation in a finite generating set.
For a basis element \(x_0\) each integer power \(x_0^a\) has length \(O(1+\log(1+|a|))\) by writing the exponent in binary, using one conjugation by the dilation and at most one copy of \(x_0^{\pm1}\) at each step.
Thus the length of \(m\) in (2) is at most \(C_1\log(2+l)\).
Choose \(\eta C_1<1/2\).
Then \(\exp(\eta |m|)=o(\sqrt{l/h(l)})\).
The number of lattice points at each \(l\) is polynomially bounded, so (3) follows.

### Inserting the comparison and obtaining a single diagonal coefficient

Use the injective system of C2620 with entries linear in the comparison.
For every use of \(p=r(u,v)\) on an input \(x_0\) introduce an output variable \(y_0\) and equation
\[
                             V y_0=U x_0 .
\]
An integer multiplier is applied to the new output in the old equation.
Each solution on the Hilbert space is uniquely \(y_0=p x_0\) by (6) and injectivity of \(V\).
The resulting bounded square \(R\) is injective.
Lifting by these outputs preserves the old residual norm, retains the original inputs and has closed range with the same trace dimension on every input subspace given by a spectral projection.
Indeed the lift is a bounded graph with a contractive coordinate inverse, so polar decomposition preserves that dimension.
As in [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) the lifted space misses the spectral space strictly above the original threshold.
Thus passing to \(R\) preserves the lower bound in (4).

Form the selfadjoint matrix
\[
                   T=\begin{pmatrix}0&R\\R^*&0\end{pmatrix}
\]
of size \(b\).
The adjoint is injective by polar decomposition of the injective square in the finite algebra.
Hence \(T\) is injective and the positive count doubles.
Write \(T=T_0+\sum_i \epsilon_i v_i^* D v_i\), with \(T_0\) integral selfadjoint, \(\epsilon_i=\pm1\), and \(v_i\) integral rows of length \(b\).
In fact every off-diagonal occurrence of a group conjugate of \(D\) with its adjoint is the polarization
\[
       (v+w)^*D(v+w)-v^*Dv-w^*Dw
\]
for the two corresponding coordinate rows multiplied on the left by the inverse of the conjugating element.
Use repetitions for integer coefficients.
Append one negative row for each coordinate to offset \(D I_b\).
With the enlarged list we have
\[
                      T=T_0+D I_b+\sum_i \epsilon_i v_i^* D v_i .
\]

Start the new matrix with \(T_0+D I_b\) and adjoin one diagonal block
\[
                    B_i=-\epsilon_i D^\sigma
\]
per listed row, joined to the original coordinates by the lower left row \(d v_i\) and its adjoint above.
There are no other off-diagonal blocks between new positions.
Every \(B_i\) is a group conjugate of \(D\) by the exchange of pairs and, when needed, the exchange of \(z,z'\).
It is injective with zero logarithm.
For a first input \(x_0\) the unique solution with zero lower outputs is
\[
                      y_i=\epsilon_i (F/F') v_i x_0
\]
since \(D^\sigma(F/F')=d\).
In particular these lifts are bounded even though the inverse of the block need not be bounded.
The upper residual is exactly \(T x_0\), because \(dF/F'=D\).
Thus the enlarged selfadjoint matrix is injective and retains the lower counts by the same graph argument.

Finally conjugate by a diagonal group unitary, the identity on the original positions and undoing each of the conjugations on the added diagonal.
All the connecting rows remain integral.
The resulting matrix has the form \(Y=A+D I_k\) in the statement, with the same singular law.
Equation (4) follows from C2620 (1) and integration of the tail, since \(Y\) is bounded.
None of these graph comparisons requires approximating \(D\) by a finite group sum.

## Current assessment

[Selected decision](#decision-reviewed-single-dyadic-coefficient)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:25 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One torsion-free group, one injective dyadic coefficient of zero logarithm, power estimates for abelian polynomial matrices, weighted summability and a divergent injective selfadjoint matrix. |
| argument | [Argument](#argument) | The signed permutations and dilation, individual abelian tests, recovery of the comparison and a monic selfadjoint realization with bounded graph lifts. |
| dependency | [C2620](Yin_C_A2620_v1.md#decision-reviewed-common-permutation-action) | A single system on the permutation group with one comparison and the specified tail. |
| dependency | [C2621](Yin_C_A2621_v1.md#decision-reviewed-simultaneous-rounding) | The smooth reciprocal pair, dyadic heights, logarithmic comparison and absence of flat polynomial tests. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral dimension comparison by lifting input subspaces. |
| support | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | Earlier diagonal absolute value example, only for comparison. |

### Decision reviewed-single-dyadic-coefficient

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:28 |
| status | proved |
| reason | Both bounded graph lifts retain the measured input trace, with all auxiliary diagonals conjugate to the one coefficient. The scalar, abelian, Fourier and word-length estimates hold simultaneously. The coefficient has infinite support, leaving the integral problem open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One torsion-free group, one injective dyadic coefficient of zero logarithm, power estimates for abelian polynomial matrices, weighted summability and a divergent injective selfadjoint matrix. |
| argument | [Argument](#argument) | The signed permutations and dilation, individual abelian tests, recovery of the comparison and a monic selfadjoint realization with bounded graph lifts. |
| dependency | [C2620](Yin_C_A2620_v1.md#decision-reviewed-common-permutation-action) | A single system on the permutation group with one comparison and the specified tail. |
| dependency | [C2621](Yin_C_A2621_v1.md#decision-reviewed-simultaneous-rounding) | The smooth reciprocal pair, dyadic heights, logarithmic comparison and absence of flat polynomial tests. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral dimension comparison by lifting input subspaces. |
| support | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | Earlier diagonal absolute value example, only for comparison. |
| review | [R2603](../audits/reviews/Yin_R_A2603_v1.md#finding) | Isolated independent review of the entire result including the two substitutions, the overgroup, and the precise uses of C2620 and C2621. |
