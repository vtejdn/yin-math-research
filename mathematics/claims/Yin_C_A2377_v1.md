---
author: Yin
---

# Interpolation on finite orbits for repeated first differences

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) for Yin.
Higher differences along a finite orbit can be recovered once one value is known, even though transport around the orbit can be nontrivial.
Interpolation uses rational operations, so the return to integral coefficients will use a separate cyclic division.
These two steps remove the orbit condition in the nonamenable case.

## Statement

Use the regular trace \(\tau\), affiliated algebra \(U_G\) of a discrete group \(G\), and \(\mathcal A_{\Lambda,d}\) of [C2371 v2](Yin_C_A2371_v2.md#statement).
These are the sums of abelian fractions of length at most \(d\) with weights in an additive subgroup \(\Lambda\) of \(\mathbb C\), with commuting infinite-order directions within each term.
Write \(\mathcal A=\bigcup_d\mathcal A_{\mathbb C,d}\).
Take \(r\ge2\) infinite-order directions \(s_i\), positive integers \(p_i\), and put
\[
  \begin{split}
      L&=\langle s_1,\ldots,s_r\rangle,\qquad
      A_i=(1-s_i)^{p_i},\qquad \Delta z=(A_i z)_i,\\
      Y_i&=A_i^{-1}X_i,\quad X_i\in\mathcal A_{\Lambda,d},\qquad
      T=(Y_i-Y_1)_{i=2}^r .
  \end{split}
\]

Suppose \(L\) is nonamenable.
With no restriction on the orbits of the individual directions,
\[
  \liminf_{u\to\infty} u\,\tau\mathbf1_{(u,\infty)}(|T|)=0
  \quad\Longrightarrow\quad
  \boxed{\quad Y_i-Y_1\in\Lambda[G],\qquad
                 Y_i\in\mathcal A_{\Lambda,d+p_i}\quad(1\le i\le r).\quad}  \tag{1}
\]
The representation of \(Y_i\) has the direction control of [C2371 v2 (3)](Yin_C_A2371_v2.md#a-criterion-on-an-ideal).
There is also a representation of each \(Y_i\) with coefficients in the rational span of \(\Lambda\) of length at most \(d\), where each positive length term uses only powers of directions from a single input term and at most its number of factors.

The equality \(T=0\) persists under finitely many true word equalities on the labels, with the original infinite orders and within-term commutations assumed.
This needs no nonamenability at the destination.

### A closed family of pairs

For \(r=2\) also allow the following alternatives to nonamenability.

* Both exponents are one.
* Nonzero powers of the directions commute or nonzero powers generate a torsion-free metabelian group.
* Nonzero powers generate a group with torsion-free abelian normal subgroup and cyclic quotient.

Under the union of these hypotheses the first conclusion of (1) and the equality transfer hold.
In particular they apply to
\[
                 (1-s)^{-p}X+(1-t)^{-q}Y+Z                            \tag{2}
\]
with \(X,Y,Z\) sums of abelian fractions, by changing signs and absorbing \(Z\).

Fix a format as in [C2364](Yin_C_A2364_v1.md#formats-and-finite-tests), additionally allowing (2) with the same \(s,t,p,q\) in each entry of a given row.
Allow different positive powers within a row by clearing up to the maximum on each side with integral numerators.
Count the actual number of factors per term in the original spectral length bound.
Assume a closed family of markings specified by effectively enumerable exclusions of finite word patterns, on which the indicated pair hypothesis holds at every point for each such row.
In particular this allows torsion-free metabelian first groups with no bound on generators, relations or ranks of abelian subgroups.
The group containing those first groups need not be amenable.

Then **all** the finite word tests, projection and row estimates of [C2364 (3)–(7)](Yin_C_A2364_v1.md#bounds-from-minors-of-ordinary-matrices) hold for this enlarged format.
In particular for \(C A A^*=A^*\), the kernel projection of \(A\) is in the complex group ring, its support lies in a computable finite list of words, and its summed trace is integral for torsion-free \(G\).
Under the same solution hypothesis, for a nonzero integral \(A\) with height \(H\) and at most \(h\) terms per entry, the logarithmic determinant with zero omitted is at least \((\log H)/h-K\) when the ordinary systems of the rows of \(CA\) have rank at most one.
Here \(K\) depends only on the format and the presentation of the promises, and the general estimates retain the minors of the ordinary systems.
There is no assertion that every integral matrix admits a solution of these forms.

## Argument

### Recovering a primitive from a finite support bound

Work on \(G/B\), with \(B\) any finitely generated free abelian subgroup.
Every \(L\)-orbit is infinite since otherwise an abelian subgroup would have finite index in \(L\).
Use vector spaces as fibers, with linear isomorphisms implementing the group action.
We prove the following version of [C2362's recovery](Yin_C_A2362_v1.md#finite-recovery-for-a-column-of-differences).
For a finite set \(S\) of positions there is a fixed finite rational linear combination of coordinate restrictions and group transports recovering any finitely supported \(z\) from
\[
                    \Delta z=b,\qquad\operatorname{supp} b\subset S.
\]
It also recovers square summable solutions for Hilbert fibers with unitary transports.
The procedure gives a finite output even on arbitrary right sides supported in \(S\), and commutes with maps respecting the transports.

For each individual generator mark the following parts of its orbits.

* On an infinite orbit recover \(z\) by inverting one difference at a time, as in [C2348](Yin_C_A2348_v1.md#argument).
  After transport to a common fiber an ordinary difference of finite support gives two constant tails.
  Both vanish for a finitely supported or square summable solution.
  Every intermediate difference has the required support or summability property.
  Thus only the finite interval spanned by the positions in \(S\) on this orbit can contribute, and all values are obtained by finite summation.
  Mark this interval and its incident edges in this direction.
* On a finite orbit meeting \(S\), mark the whole orbit and its edges in this direction.

Only finitely many edges have been marked in all.
On any unmarked finite orbit of \(s_i\), a zero at one point implies zero throughout.
Indeed put \(w_j=s_i^{-j} z(s_i^j y)\) in the fiber of \(y\), with \(s_i^{-j}\) denoting transport.
Vanishing of the \(p_i\)-th differences makes \(w_j\) a polynomial of degree less than \(p_i\) on all of \(\mathbb Z\).
A zero repeats at all multiples of the orbit length, so the polynomial vanishes.
In the Hilbert case \(\|w_j\|\) is bounded by the maximum over the finite orbit, so the polynomial is constant by testing against vectors.
On every unmarked edge of an infinite orbit both values vanish by the preceding support bound.

Consequently on the components after deleting the marked edges, zeros propagate and, in the Hilbert case, the norms are constant.
The solution vanishes on all infinite components.
There are only finitely many finite components, since each meets an endpoint of a deleted edge.
From each of their vertices take a fixed path to an infinite component in the original orbit graph.
Such a component exists in the same orbit since deleting finitely many edges splits a connected graph into only finitely many components.

Recover backwards along each path from zero.
For an infinite generator orbit use the finite summation already described.
For a finite orbit of length \(n\), now possibly with inhomogeneous equation, take a known value \(z(y)\) and form \(w_j\) as above.
The transported right side gives
\[
            \sum_{l=0}^{p_i}(-1)^l\binom{p_i}l w_{j-l}
                          =s_i^{-j} b_i(s_i^j y).
\]
Choose a particular solution on \(0\le j\le p_i n\) by setting its first \(p_i\) values to zero and recursing forward for \(j\ge p_i\).
The remaining homogeneous sequence agrees there with a polynomial of degree less than \(p_i\), by the ordinary difference identity.
Its values at \(0,n,\ldots,(p_i-1)n\) are known from \(z(y)\) by transport and subtraction.
Rational interpolation gives the value at any desired index in \(0,\ldots,n-1\).
Transport back to the required fiber.
This proves all the stated recovery properties, including the case of orbit length one.

### Descent with rational interpolation

Nonamenability implies \(\Delta^*\Delta\ge\lambda I\) in the regular representation for some \(\lambda>0\).
Indeed approximate common kernel vectors would be almost invariant under each \(s_i\) by the power mean inequality, contradicting [the level set argument of C2251](Yin_C_A2251_v1.md#recovering-a-continuous-vector-on-the-cosets).
Let
\[
           B_\Delta=(\Delta^*\Delta)^{-1}\Delta^*,\qquad
           P=I-\Delta B_\Delta .
\]
Then every entry of \(P X=P(X-\Delta Y_1)\) satisfies the tail condition in (1), since \(X_i-A_iY_1=A_i(Y_i-Y_1)\).
Here finite bounded multiples of a single column use one common cutoff as in [C2362 (3)](Yin_C_A2362_v1.md#argument).

We spell out the use of [the nonamenable argument of C2362](Yin_C_A2362_v1.md#the-nonamenable-case).
It gives
\[
                   X=\Delta W+F,\qquad
                   W\in\mathcal A,\quad F\in(\mathbb C G)^r.           \tag{3}
\]
The following checks justify replacing the simple differences by their powers there.

* In [the quotient setup of C2348](Yin_C_A2348_v1.md#columns-with-coefficients-on-a-quotient) the entries of \(\Delta\) are finite group sums.
  The gap gives norm approximations for \(B_\Delta,P\), and their actions on \(G/K\) for the free abelian kernels \(K\) of finite rank there have the same identities.
  For finite input of zero projected output, applying \(B_\Delta\) gives a square summable solution.
  It is finite by the recovery just proved.
  This proves the zero output case from the finite remainder case, including at the base of the rank induction.
* The [choice of critical lattice](Yin_C_A2348_v1.md#choosing-the-critical-lattice) and [smaller quotient equation](Yin_C_A2348_v1.md#the-equation-on-the-smaller-quotient) use only those block approximations, the commutation with right multiplication and the small tail on each output.
  The terms in (6)–(11) there depend on the entries of \(P\) through those blocks, with no bound needed on the degrees of the finite sums in \(\Delta\).
  The preimages of coefficient subgroups used there remain free abelian of finite rank, so the recovery applies at each new stage.
* In [the return from the quotient](Yin_C_A2348_v1.md#returning-from-the-quotient), equation (12) is now \(\Delta z'=b_*(\theta)\).
  The induction gives a finite solution over the quotient coefficients.
  Separation gives the equations on the fibers modulo lower rank as there.
  The recovery on \(G/\widetilde B_0\) commutes with the maps to those fibers, so its use on the original numerator column kills all the required leading images simultaneously.
  Each step is a rational sum of monomial transports.
  This does not raise pole orders or introduce maximizing translates at the same ratio and codimension.
  The same strict decrease of critical data gives (3) after the initial finite-index splitting on right groups.

In particular \(Y_i=W+A_i^{-1}F_i\in\mathcal A\), since a group term after one cyclic inverse power is an abelian fraction by conjugation.
By [C2371 v2 (3)](Yin_C_A2371_v2.md#recovering-the-original-coefficients) applied to the exact input \(A_iY_i=X_i\), we have the integral coefficient and length assertions in (1).
The tail condition for each entry of \(T\) then gives \(Y_i-Y_1\in\Lambda[G]\) by [C2348 (4)](Yin_C_A2348_v1.md#statement) with no first list.

### Keeping the input length with rational coefficients

Use the exact equations
\[
                     \Delta Y_1=(X_i-A_i(Y_i-Y_1))_i .
\]
The extra terms on the right are finite and in \(\Lambda[G]\).
Use [the second descent of C2348](Yin_C_A2348_v1.md#returning-to-the-original-coefficients) as in [C2362](Yin_C_A2362_v1.md#restoring-the-coefficients-and-transferring-equality).
At each maximal positive rank, after splitting and comparison modulo the lower ranks, apply the recovery to the right side before passing to the quotient.
By uniqueness and compatibility this gives the primitive there modulo lower ranks.
Subtract the result from the primitive and its image from the right side.
As in (13) of C2348, the residuals reduce to smaller ranks.
The right side keeps the powers and length control by [C2333 (1)](Yin_C_A2333_v1.md#lattice-directions), now with the rational span of \(\Lambda\) since the recovery uses rational operations.
At rank zero recover the remaining finite solution on \(G\) itself.
Adding the finite differences gives the same bounds for every \(Y_i\).
This gives the second representation without requiring integral interpolation on finite orbits.

When \(T=0\) retain a common primitive from either representation, working in the subgroup of the labels by the regular coset decomposition.
Apply [C2333 (4)](Yin_C_A2333_v1.md#positive-word-tests) to the abelian fraction relations \(A_iY_1=X_i\), keeping the needed word, power and conjugation identities.
This proves the transfer since each \(A_i\) remains invertible.

### Uniform tests for the enlarged row format

The remaining alternatives for a pair follow respectively from [C2362](Yin_C_A2362_v1.md#statement), [C2378](Yin_C_A2378_v1.md#statement) and [C2371 v2](Yin_C_A2371_v2.md#statement), with commuting powers handled by the last input.
As in [C2364](Yin_C_A2364_v1.md#testing-the-enlarged-family), a positive certificate either uses commuting powers to clear both denominators or gives a common abelian fraction primitive.
The simple case of C2362 uses commuting powers for a virtually abelian group and the controlled primitive otherwise.
In all other cases without commuting powers proved here the primitive also has coefficients in the rational span of the input weights and directions from nonzero powers or conjugates of powers of the input labels.
Thus for the original variables each verification uses rational substitutions and positive word tests for abelian fractions.
The verification puts every vector in the kernel in a rationally defined subspace of the kernel.
In particular one can enumerate certificates of equality for rational vectors as in C2364, without having to recognize which group alternative holds.

In the closed family these certificates and the [strict moment tests of C2334](Yin_C_A2334_v1.md#a-lower-spectral-count-from-ordinary-moments) give a searchable cover, including when nonamenable groups tend to amenable ones in the family.
The strict estimates use the triangular equations with repeated factors, which retain their invertible diagonal entries.
The conclusion on kernels and counts in C2364 (3) follows by the same finite cover argument.
In this assertion the structural alternative is a promise for the entire closed family.
For the example of torsion-free metabelian first groups one can enumerate the torsion-free conditions on words of the two generators and the identities making the derived group abelian.
The latter identities are commutations of commutators of words.
This gives a closed family with the required effective description.

Right multiplication by a group term preserves (2), only changing endpoints and conjugating second directions.
The bounded entries of \(CA\) for a solution, and their linear combinations, belong to the group ring with the original additive coefficients by (1) for the corresponding pair.
These are exactly the inputs for the [projection and finite support step of C2364](Yin_C_A2364_v1.md#the-projection).
For linear combinations one uses the weights of the combination itself in the expanded format.
If powers differ, expanding up to the maximum uses only integer substitutions.
The ordinary linear systems of C2364 still act on the original variables with any such substitutions made.
The estimates from their minors use only the kernel test and the projection equation.
The spectral estimates use the circle law and rank subadditivity for the original individual factors, so the lengths for that purpose can be taken before expansion.
The proof of (4)–(7) there therefore applies without change to the enlarged family.

## Current assessment

[Selected decision](#decision-reviewed-interpolation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:12 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Column implication, the two representations, equality transfer and the enlarged uniform estimates for pairs. |
| argument | [Argument](#argument) | Whole proof including interpolation with arbitrary transports, both descents and the inputs for the row estimates. |
| dependency | [C2251](Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Spectral gap from nonamenability for powers. |
| dependency | [C2362](Yin_C_A2362_v1.md#decision-reviewed-arbitrary-pair) | Nonamenable proof with simple differences, common cutoff and two arbitrary simple directions. |
| dependency | [C2348](Yin_C_A2348_v1.md#decision-reviewed-successive-products) | Quotient induction, critical lattice argument, second descent and weak tails of abelian fraction sums. |
| dependency | [C2332](Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Separation modulo lower ranks on quotient fibers. |
| dependency | [C2371 v2](Yin_C_A2371_v2.md#decision-reviewed-normal-abelian) | Original coefficient recovery, commuting powers and abelian kernels with cyclic quotient. |
| dependency | [C2333](Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Integral rank reduction and positive word tests. |
| dependency | [C2378](Yin_C_A2378_v1.md#decision-reviewed-metabelian-grid) | The pair hypothesis with torsion-free metabelian powers. |
| dependency | [C2334](Yin_C_A2334_v1.md#decision-reviewed-uniform-fractions) | Strict moment tests and effective covers. |
| dependency | [C2364](Yin_C_A2364_v1.md#decision-reviewed-row-bounds) | Format, projection, support, height and row estimates under the indicated tests and coefficient reduction. |

### Decision reviewed-interpolation

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:18 |
| status | proved |
| reason | Interpolation on a finite orbit recovers the transported values from a single known value and the higher differences. The second descent uses rational weights while the cyclic test separately recovers the original ones. R2346 verifies the proof and the uniform tests with the solution hypothesis of C2364, repeated explicitly in the height corollary. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Column implication, the two representations, equality transfer and the enlarged uniform estimates for pairs. |
| argument | [Argument](#argument) | Whole proof including interpolation with arbitrary transports, both descents and the inputs for the row estimates. |
| dependency | [C2251](Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Spectral gap from nonamenability for powers. |
| dependency | [C2362](Yin_C_A2362_v1.md#decision-reviewed-arbitrary-pair) | Nonamenable proof with simple differences, common cutoff and two arbitrary simple directions. |
| dependency | [C2348](Yin_C_A2348_v1.md#decision-reviewed-successive-products) | Quotient induction, critical lattice argument, second descent and weak tails of abelian fraction sums. |
| dependency | [C2332](Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Separation modulo lower ranks on quotient fibers. |
| dependency | [C2371 v2](Yin_C_A2371_v2.md#decision-reviewed-normal-abelian) | Original coefficient recovery, commuting powers and abelian kernels with cyclic quotient. |
| dependency | [C2333](Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Integral rank reduction and positive word tests. |
| dependency | [C2378](Yin_C_A2378_v1.md#decision-reviewed-metabelian-grid) | The pair hypothesis with torsion-free metabelian powers. |
| dependency | [C2334](Yin_C_A2334_v1.md#decision-reviewed-uniform-fractions) | Strict moment tests and effective covers. |
| dependency | [C2364](Yin_C_A2364_v1.md#decision-reviewed-row-bounds) | Format, projection, support, height and row estimates under the indicated tests and coefficient reduction. |
| review | [R2346](../audits/reviews/Yin_R_A2346_v1.md#finding) | Independent inspection of the full statement and argument including the row estimates under the solution assumptions. |
