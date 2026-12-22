---
author: Yin
---

# A radical that cannot be finitely generated at a wreath product

If uniform determinant bounds fail on torsion-free groups but the integral of the distance of each small singular mass to the integers stays uniformly bounded, one already gets an obstruction at a **single finitely generated group**.
Its localization at the matrices of full rank surjects onto the actual division closure with a radical that is not finitely generated as a two-sided ideal.
The group is the wreath product of the limiting group with the integers.
We do not assume there is a least positive order of vanishing.

I developed this argument on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S3](../strategies/Yin_S_A0003.md#route).
Two issues arise on adjoining the shift to [C1290](Yin_C_A1290_v1.md#the-integer-line).
Periodic assignments of the marked groups detect the orders on the base, and a square-zero extension of a skew Laurent series ring records the relations to first order.

## Statement

Let \(P_j\to G\), the paired groups \(H_j\), \(k\) and \(\omega\) satisfy the [hypotheses of C1290](Yin_C_A1290_v1.md#rings-and-tests-on-finite-products) for all finite products.
In particular assume a rank loss on \(P\).
Put
\[
                    L=G^{(\mathbb Z)},\qquad
                    W=G\wr\mathbb Z=L\rtimes\langle u\rangle ,
\]
where \(u\) shifts positions by one.
For any group used below, denote by \(D\) with the group subscript the division closure of its group ring over \(k\) in the affiliated algebra for left convolution and the group trace.
Write \(S\) with that subscript for the universal localization of the group ring at matrices invertible over this closure, and \(I\) for the kernel of evaluation to the closure.
Use the minimum order \(w_L\) of C1290 on \(S_L\), taking the minimum over assignments of \(P,H,G\) to the finitely many coordinates in each expression.

Then \(D_W\) is a division ring, \(I_W\) is the Jacobson radical of \(S_W\), and
\[
             \boxed{\quad I_W\text{ is not finitely generated
                                    as a two-sided ideal of }S_W.\quad}        \tag{1}
\]
If there is a least finite order on \(I_L\), then even
\[
                    \operatorname{Tor}_1^{kW}(D_W,D_W)
\]
is not finitely generated as a \(D_W\)-bimodule.
Here finite generation as a bimodule permits both left and right multipliers in the division ring.
No condition on dispersion in the wreath products is needed.

In particular, under the [integrated distance bound of C1193](Yin_C_A1193_v1.md#when-the-bound-controls-determinants) for rational pencils on all torsion-free groups, the following condition suffices for uniform determinant bounds on that class.
For every finitely generated torsion-free \(G\) with integral rational matrix ranks on every finite power, require \(I_{G\wr\mathbb Z}\) to be finitely generated as a two-sided ideal.
This is by contraposition using C1290, since \(G\) and \(W\) in that application are finitely generated and torsion-free.
Finite generation of \(W\) follows by shifting generators at zero, and every torsion element has zero image in the integer quotient and then is trivial on the base.
This criterion does not establish either sufficient hypothesis.

## Argument

### Adjoining the shift

By C1290, \(D_L\) is a division ring.
Let \(\beta\) be conjugation by \(u\) on the base, also acting on its division closure and localization.
Write \(W_m=L\rtimes\langle u^m\rangle\) for \(m\ge1\).
We use
\[
                     D_{W_m}=D_L(u^m;\beta^m),                       \tag{2}
\]
the skew rational division ring, including \(m=1\).
We give details to ensure this uses no rank assumption on \(W_m\).

Every nonzero skew Laurent polynomial with coefficients in \(D_L\) acts by an affiliated unit.
Indeed after multiplication by a power take degrees \(0,\ldots,d\) with nonzero constant coefficient, and restrict inputs to the \(l\) cosets of heights \(0,\ldots,l-1\) in units of \(m\).
All outputs have heights between zero and \(l-1+d\).
The first \(l\) output equations give a triangular \(l\)-square system over \(D_L\) with diagonal conjugates of the nonzero constant coefficient.
On the input cosets this proves injectivity on the domain.
More explicitly, one can first multiply on the left by a bounded injective group von Neumann algebra element over \(L\) clearing the finitely many left coefficients \(a_i\), for instance \((I+\sum_i a_i a_i^*)^{-1/2}\).
The resulting bounded matrix still has injective diagonal and has the same affiliated kernel.
The closure of the range of its restriction thus has trace dimension \(l\) over \(L\).
The global range projection is over \(W_m\), so its compression to these \(l+d\) output cosets has trace \((l+d)\) times its \(W_m\)-trace, by right translation of the identity vector to the coset representatives.
The compression dominates the restricted range projection.
Letting \(l\) increase gives full range and hence an affiliated unit by finiteness of the trace.

The [cyclic fraction argument of C513](Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant) gives (2).
For two polynomials supported in degrees \(0,\ldots,d\), a nonzero common left multiple exists by solving for two left multipliers of degrees at most \(l\), since \(2(l+1)>l+d+1\) for large \(l\).
The skew Laurent polynomial ring is a domain by its extreme terms.
Clearing denominators therefore identifies the fractions both in the affiliated algebra and in the skew Laurent series with degrees bounded below.
The fractions exhaust the division closure.

By the [border argument of C1239](Yin_C_A1239_v1.md#localization-and-first-tor), each \(S_{W_m}\) surjects onto \(D_{W_m}\) with Jacobson radical \(I_{W_m}\).
Also
\[
                          I_W=S_W I_L S_W,                           \tag{3}
\]
where the right side is the ideal generated by the image of \(I_L\).
Indeed the quotient of \(S_W\) by that ideal receives \(D_L\) and the shift, with the skew relation.
Every nonzero skew Laurent polynomial over \(D_L\) becomes a unit there, since a lift to \(S_W\) has nonzero reduction by (2).
Thus the quotient receives \(D_W\) by clearing common denominators.
This map and the reduction to \(D_W\) are inverse.
One composite fixes the generators of the division ring, and the other fixes the images of the group ring and hence also every defining inverse of the localization.

### Periodic assignments

Let \(\sigma\) be a periodic assignment of \(P,H,G\) to the integer positions, of period \(m\).
Use \(E_\sigma\) for the division ring in the rank limit for this assignment, taking the union over finite sets of positions.
This is well defined since adding unused positions preserves all ranks, evaluations and logarithms by the subgroup inclusions.
Specifically use [C1191](Yin_C_A1191_v1.md#two-alternatives) on each finite set, including the case without loss when the value on nonzero elements is zero.
Thus \(E_\sigma\) has a valuation \(v_\sigma\) into \(\Gamma\) with zero assigned infinity, and the evaluation of \(S_L\) is in its valuation ring with reduction given by the marked copy of \(D_L\).
Use \(v_\sigma\) also for the resulting order on \(S_L\).
Translation by \(m\) gives a valuation preserving automorphism \(\alpha\) of \(E_\sigma\) lifting \(\beta^m\) on this copy, since the finite tests are unchanged up to relabeling.

Extend the valuation to \(E_\sigma(t;\alpha)\) by taking the minimum coefficient value on nonzero skew Laurent polynomials and subtracting the denominator value on fractions.
Indeed the polynomial minimum is multiplicative in additive notation.
Among pairs of terms attaining the sum of the minima, use the lowest degree on each side.
Their product is the unique contribution at that degree of the specified least value.
The sum inequality is immediate, and clearing common left denominators extends both rules to fractions.
The residue contains a copy of \(D_L(t;\beta^m)\).
In fact the image of \(t\) implements the shift on the residue copy of \(D_L\), and every nonzero Laurent polynomial there survives by the minimum rule, so its fractions embed.

Consequently sending \(u^m\) to \(t\), together with the assignment on \(L\), gives a map of \(S_{W_m}\) to the valuation ring in this rational extension.
Every defining matrix reduces to an invertible matrix by (2), and elimination on unit pivots gives an inverse over the valuation ring.

Act on the right \(kW_m\)-module \(kW\) by left multiplication, with basis \(1,u,\ldots,u^{m-1}\).
This gives a homomorphism
\[
           S_W\longrightarrow M_m(S_{W_m})
                   \longrightarrow M_m(\mathcal O_\sigma),           \tag{4}
\]
where \(\mathcal O_\sigma\) is the valuation ring just constructed.
For the first map the finite-index matrix representation on group elements is integral and on \(\ell^2\) it is the left action under the unitary coset identification.
Thus a defining matrix invertible over \(D_W\) has injective action there, so its represented matrix has no kernel over \(D_{W_m}\).
Indeed a nonzero kernel column over this division ring would give one of affiliated operators, impossible for an affiliated unit.
It is therefore invertible over that division ring, which proves that the first map exists.

The image of \(a\in S_L\) in the first step of (4) is diagonal with entries \(\beta^{-r} a\) in \(S_{W_m}\) for \(0\le r<m\), by the basis action on group elements and uniqueness of extension to the localization.
In the last ring every entry of its image thus has value at least \(w_L(a)\).
The first diagonal entry has value \(v_\sigma(a)\).
For any fixed \(a\) one can achieve \(v_\sigma(a)=w_L(a)\) by choosing the periodic assignment to extend a minimizing assignment on its finite set of positions.
A period larger than the diameter of that set suffices.

If \(I_W\) were finitely generated, (3) would give a finite list \(a_i\in I_L\) whose images generate \(I_W\).
Indeed collect the finitely many base relations used in (3) for the proposed generators.
By (4), for every \(a\in I_L\) one has
\[
                            w_L(a)\ge\min_i w_L(a_i).
\]
Choose the periodic assignment for \(a\), then use the value bound on all entries of the generators and nonnegativity on the outside factors.
We use infinity for an empty minimum.
By C1290 there is some finite order, so the list would supply a least finite order.

### Recovering the conormal module on the base

Put \(A=S_L/I_L^2\), \(M=I_L/I_L^2\).
Use the skew Laurent series ring \(A((u;\beta))\) with degrees bounded below.
It maps onto \(D_L((u;\beta))\) with square-zero kernel \(M((u;\beta))\), since every coefficient in a product is a finite sum.
It receives \(kW\) by the natural maps on the base and shift.
Every defining matrix of \(S_W\) is invertible there.
Indeed it reduces to an invertible matrix by (2), and after lifting the inverse the two errors square to zero, giving a left and a right inverse by one correction in each case.
Hence we have a map
\[
                    S_W\longrightarrow A((u;\beta))
\]
whose reduction factors through \(D_W\) by (2) and uniqueness of extension.
On \(S_L\) the map is coefficientwise reduction to \(A\) in degree zero, also by uniqueness.
This yields a \(D_W\)-bimodule map
\[
                      I_W/I_W^2\longrightarrow M((u;\beta))          \tag{5}
\]
whose image contains every constant series from \(M\).
The actions on the range use (2), since the ideal is square-zero.

If \(I_W/I_W^2\) were finitely generated over \(D_W\) on both sides together, by (3) one could take the generators to be the images of a finite list from \(I_L\).
Denote the corresponding classes in \(M\) by \(m_i\).
Take the constant coefficient in (5) for any expression in these generators.
In a product of the form \(d m_i e\), with \(d,e\) in \(D_W\), use the skew Laurent expansions of \(d,e\) with coefficients on the left.
The constant coefficient is a finite sum of
\[
                         d_r\,\beta^r(m_i)\,\beta^r(e_{-r}),
\]
where \(d_r,e_{-r}\in D_L\).
Thus the translates of the \(m_i\) generate \(M\) over \(D_L\) on both sides.
At a least finite order this contradicts [C1290](Yin_C_A1290_v1.md#independence-and-translations).
The [identification of C1239 (1)](Yin_C_A1239_v1.md#localization-and-first-tor) gives the asserted conclusion for the first Tor group, using just the localization and division quotient in that identification.

In particular finite generation of \(I_W\) would first give a least finite order by (4), and would then give finite generation of its conormal bimodule by reduction of the generators.
This proves (1).

## Current assessment

[Selected decision](#decision-reviewed-wreath-radical)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T17:47 |
| status | open |
| reason | The periodic assignment test and the descent of finite generation through the square-zero extension await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All assumptions, division closure, radical, first Tor and the uniform criterion. |
| argument | [Argument](#argument) | Cyclic restriction, (2)–(5), order minima, constant coefficients and both obstructions to finite generation. |
| dependency | [C1290](Yin_C_A1290_v1.md#the-integer-line) | The tests, nonzero order on the base, and the conormal obstruction under a minimum. |
| dependency | [C513](Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant) | Fractions and skew Laurent series after independence of the powers. |
| dependency | [C1239](Yin_C_A1239_v1.md#localization-and-first-tor) | Local rings with division quotients and the conormal identification with the first Tor group. |
| dependency | [C1191](Yin_C_A1191_v1.md#two-alternatives) | Valued division rings on the finite subsets used in periodic assignments. |
| dependency | [C1193](Yin_C_A1193_v1.md#when-the-bound-controls-determinants) | The hypotheses of C1290 under the integrated distance test with failure of the uniform bounds. |

### Decision reviewed-wreath-radical

| Field | Value |
| --- | --- |
| date | 2026-12-22T17:51 |
| status | proved |
| reason | The review checks the periodic valuations, degree-zero recovery and both generation assertions. In (2) the dimension refers explicitly to the closure of the restricted range, as required in the projection comparison. The first Tor assertion retains the minimum hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All assumptions, division closure, radical, first Tor and the uniform criterion. |
| argument | [Argument](#argument) | Cyclic restriction, (2)–(5), order minima, constant coefficients and both obstructions to finite generation. |
| dependency | [C1290](Yin_C_A1290_v1.md#the-integer-line) | The tests, nonzero order on the base, and the conormal obstruction under a minimum. |
| dependency | [C513](Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant) | Fractions and skew Laurent series after independence of the powers. |
| dependency | [C1239](Yin_C_A1239_v1.md#localization-and-first-tor) | Local rings with division quotients and the conormal identification with the first Tor group. |
| dependency | [C1191](Yin_C_A1191_v1.md#two-alternatives) | Valued division rings on the finite subsets used in periodic assignments. |
| dependency | [C1193](Yin_C_A1193_v1.md#when-the-bound-controls-determinants) | The hypotheses of C1290 under the integrated distance test with failure of the uniform bounds. |
| review | [R1242](../audits/reviews/Yin_R_A1242_v1.md#finding) | Full statement, argument and criterion, including the clarified phrase on the closure of the range and the cited localization input. |
