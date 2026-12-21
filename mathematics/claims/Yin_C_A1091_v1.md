---
author: Yin
---

# Factoring a central difference at every integral precision

For [A0008](../tasks/Yin_T_A0008_v2.md#contract) on 21 December 2026 UTC, I tested how close a nontrivial central character can be to one before the matrix argument in [C756](Yin_C_A0756_v1.md#statement) loses it.
At the sign character and the prime two the difference is already zero in the residue field.
The original lines work modulo four.
By changing the number of marked points one can keep the **first power** of the difference at arbitrarily high precision.

## Statement

Take the central extensions \(H\) of [C756](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces), allowing the grid size specified below.
Write \(z\) for the central generator, \(Q=H/\langle z\rangle\), \(t=1-z\) and \(H_l=H/\langle z^l\rangle\) for \(l\ge1\).
Let \(p\) be prime and \(r\ge1\) integral.
Use the geometry of [C755](Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) with \(d=200\), \(k=\mathbb F_q\), \(q=p^a\), \(a\ge r\), and the grid of the first \(s\) elements of \(k\) in each coordinate, where
\[
           1\le s,\qquad 2d(s-1)p^{r-1}<q-1 .
\]
Then with \(N=aqs^d\), \(M=aq^d\) there is a factorization
\[
       t I_N=UV,\qquad
       U\in M_{N,M}((\mathbb Z/p^r)H),\qquad
       V\in M_{M,N}((\mathbb Z/p^r)H).                              \tag{1}
\]
The ratio \(M/N\) can be arbitrarily small for each \(p,r\).
The central kernel is infinite cyclic, \(H,Q\) are diffuse, \(Q\) is word-hyperbolic with a free normal subgroup and residually finite quotient, and mixed products of these \(H,Q\) have stably finite group rings over stably finite coefficient rings.
Each \(H_l\) has the cyclic central kernel of order \(l\) over \(Q\) and is word-hyperbolic.
For \(p=2\), the **original** \(s=\lfloor q/(4d)\rfloor\) gives (1) at \(r=2\).

There is one finitely presented diffuse group \(P\) with central \(z\) of infinite order and diffuse quotient \(P_1=P/\langle z\rangle\) such that (1) holds over \((\mathbb Z/b)P\) for **each** integer \(b>1\) with arbitrarily small ratios.
All powers of \(P\) and \(P_1\) have stably finite group rings over all fields.
Write \(P_l=P/\langle z^l\rangle\).
In particular, for every commutative unital ring \(R\) of finite positive characteristic all normalized Sylvester matrix ranks on \(R[P_l^j]\) or \(R[P^j]\), \(j\ge1\), are exactly the pullbacks of the ranks on \(R[P_1^j]\).

### Consequences at finite orders

The following two consequences apply to \(G=P_l\) for every \(l\ge2\) and every integer \(b>1\).
They apply also to \(G=H_l\) at \(b=p\) whenever (1) holds at \(r=2\) with \(M/N\le1/32\), including the original construction at \(p=2\).
Use \(N,M\) for one such pair at precision \(b^2\), with \(M/N\le1/32\).
Put
\[
         L=1+z+\cdots+z^{l-1},\qquad e=1-L/l .
\]

* For every prime \(p\mid b\), the identity of size \(N\) on \(e\) factors through \(M\) columns over \(e R_p(G)[1/p]\), where \(R_p\) is the ring of completed rational evaluations in [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
  There is one integral \(S\equiv I_N\bmod b\) having regular kernel dimension at least \((N-M)(1-1/l)\) on \(e\).
  The inverse requirement of \(\mathrm{EF}_p\) fails.
  Both conclusions about this summand hold also under any homomorphism of the original group to a group in which the image of \(z\) has order \(l\), using the image group for \(G\).
* There is an \(A\in M_{M+N}(\mathbb Z G)\) invertible over \(\mathbb Q G\) with omitted-zero logarithm in the summed regular trace
  \[
       \mathcal P_G(A)=-4(N-M)\log b+
                        \frac Nl(4\log b+3\log l)<0 .              \tag{2}
  \]
  The same formula holds for the indicated images.

In particular any homomorphism from \(P\) to a group satisfying the inverse requirement at even **one** prime sends \(z\) either to the identity or to an element of infinite order.
These conclusions leave open the inverse requirement on the infinite cyclic extension.

## Argument

### Interpolation over the integers modulo a prime power

Use the finite free ring \(O\) of rank \(a\) over \(\mathbb Z_p\) obtained by lifting a monic defining polynomial for \(k\), with residue field \(k\).
By [C686](Yin_C_A0686_v1.md#finite-coefficients-and-a-test-at-a-prescribed-precision) every nonzero residue has a unique lift which is a \((q-1)\)-st root of unity.
Use these representatives and zero, writing \([x]\) for the lift of \(x\).
For \(u\in O\) reducing to \(x\),
\[
                         u^q\equiv[x]\pmod {p^r}.
\]
Indeed raising to the power \(p\) improves a congruence modulo \(p^j\), \(j\ge1\), to one modulo \(p^{j+1}\) by binomial expansion.
Compare \(u\) with \([x]\) and use \([x]^q=[x]\).

For **any** polynomial \(f\) over \(O\) of degree at most \(D\) with \(D p^{r-1}<q-1\), and any affine line parametrized by \(x+c y\) over \(k\), I claim
\[
                   \sum_{c\in k} f([x+c y])\equiv0\pmod {p^r},   \tag{3}
\]
with coordinatewise representatives.
For a monomial of exponents \(e_i\), replace its value modulo \(p^r\) by
\[
             \prod_i \big([x_i]+[c][y_i]\big)^{q e_i}.
\]
In a term of this product let \(j_i\) denote the exponent contributed to \([c]\) by factor \(i\).
For \(j_i>0\), the identity
\(j_i\binom{q e_i}{j_i}=q e_i\binom{q e_i-1}{j_i-1}\)
shows that a term surviving modulo \(p^r\) must have \(p^{a-r+1}\mid j_i\).
This also holds for \(j_i=0\).
The constant term sums to a multiple of \(q\).
For \(J=\sum_i j_i>0\), summing \([c]^J\) gives zero unless \(q-1\mid J\), by multiplication by a representative whose \(J\)-th power differs from one by a unit.
Thus a surviving positive power would require
\[
                   p^{a-r+1}(q-1)\le J\le qD ,
\]
which is excluded by hypothesis.
This proves (3).

Use the grid polynomials of [C753](Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks), now with all \(d\) coordinates and with each grid scalar replaced by its representative.
The denominators are units.
Evaluation at the lifted grid gives the exact delta functions and products have degree at most \(2d(s-1)\).
Apply (3) on every line of C755.
In [the rectangular product of C754](Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines), the constant group label on a full line can therefore be subtracted over \(O/p^r\).
Only the marked positions remain.
At each such position the omitted word is \(z^{-1}\), giving the same diagonal \(1-z\) after the column operations and choice of sign in [C756](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces).
All operations used here are sums, products and multiplication by units.
Using the matrices of multiplication on \(O/p^r\) in a \(\mathbb Z/p^r\)-basis proves (1).

For fixed \(p,r\), take \(s=\lfloor q/(4d p^{r-1})\rfloor\) and let \(a\) tend to infinity.
Then \(N/M=q(s/q)^d\) tends to infinity.
At \(p=2,r=2\) the original \(s\) satisfies \(4d(s-1)<q-1\).
Changing the grid selects a different list of omissions in [C754 (4)](Yin_C_A0754_v1.md#lines-with-a-three-coordinate-projection), still at most one per line.
The proof of infinite order in C756 uses simultaneous free generation for precisely such a list.
Filling all positions gives the unchanged full complex.
Thus the free subgroup, residual, metric, diffuse and stable finiteness conclusions follow from the same argument there.

### One central element for all moduli

Use a recursive sequence of the preceding groups for all \(p,r\) and increasing \(a\), starting with parameters giving \(N\ge32M\).
The finite calculations for the group specify only the field, incidence data, grid and paths.
Take their restricted product and divide out the finite tuples of central powers whose exponents sum to zero.
As in [C757](Yin_C_A0757_v1.md#the-common-center-before-embedding), the resulting recursively presented group \(L_0\) contains each factor and identifies the generators \(z\).
The quotient by this common infinite cyclic subgroup is the restricted product of the full \(Q\)'s.
It has exactly the properties used in [the two embedding steps of C757](Yin_C_A0757_v1.md#keeping-the-center-through-both-hnn-extensions).
Indeed the groups \(Q\) are the same hyperbolic diffuse groups, and the proof on each finite subproduct and power uses the mixed product conclusion above.
Thus those steps give \(P\) as stated, retaining \(L_0\) with \(z\) central.
This construction allows a new sequence of grids in the finite presentation.
For any particular \(b\) take the factorizations at its exact prime powers, all with ratio less than a given positive bound.
Repeat diagonally to a common outer size and pad by zeros to a common inner width, the largest of the repeated widths.
The Chinese remainder isomorphism gives the required matrices.
A normalized Sylvester rank over \(R\) of characteristic \(b>1\) thus satisfies \(\rho(1-z)\le M/N\) for arbitrarily small ratios in each factor.
The kernel ideal for passage to the quotient is generated by these differences.
Its matrices have rank zero by subadditivity and the product inequality, so ranks descend and pull back as in [C757](Yin_C_A0757_v1.md#all-the-modular-ranks-vanish-on-the-central-difference).

### The finite order calculation

Take integral lifts with
\[
                        UV=t I_N+b^2 B .
\]
For \(j\ge1\) set
\[
       W_j=V\sum_{i=0}^{j-1}t^{j-1-i}(-b^2B)^i,\qquad
                   U W_j=t^j I_N-(-b^2 B)^j .                       \tag{4}
\]
On \(e\), \(t\) is invertible in the rational group ring of the cyclic kernel.
Write \(u_j\) for the element of that group ring equal to \(t^{-j}\) on \(e\) and zero on \(1-e\).

For each prime \(p\mid b\), extend the \(p\)-adic valuation to a splitting field as in [C686](Yin_C_A0686_v1.md#finite-coefficients-and-a-test-at-a-prescribed-precision), with \(v(p)=1\).
Every nontrivial \(l\)-th root \(\xi\) has \(v(1-\xi)\le1\).
It has valuation zero for the difference if the prime-to-\(p\) part is nontrivial, and the valuation is \(1/\varphi(p^h)\) at exact order \(p^h>1\).
The Fourier inverse formula on the cyclic kernel is a sum with denominator \(l\) and weights roots of unity.
Consequently every coefficient of \(b^{2j}u_j\) has valuation at least
\[
                   2j v_p(b)-j-v_p(l).
\]
Choose \(j\) making this at least \(v_p(b)\) at every prime divisor.
The rational coefficients now have denominators prime to \(b\).
Choose a positive common multiple \(\lambda\) of the denominators congruent to one modulo \(b\).
Then
\[
            S=\lambda(I_N-u_j(-b^2 B)^j)\equiv I_N\pmod b
\]
is integral and \(e S=\lambda u_j U W_j\).
This gives the kernel bound by the trace \(1-1/l\) of \(e\).
At each prime dividing \(b\) the inverse of \(S\) exists in \(R_p(G)\) by the definition of that ring.
Multiplying the factorization by this inverse gives \(e I_N\) through \(M\) columns, since \(R_p(G)[1/p]\) contains \(\mathbb QG\) by using scalar pivots prime to \(p\).
This calculation makes no requirement that the inverse of \(t\) on the whole summand be integral after multiplication by just \(p\).

For (2) use
\[
           Y=t^2+b^4 L,\qquad
           A=\begin{pmatrix}
              b^4 I_M & W_2\\
              U & (U W_2-Y I_N)/b^4
              \end{pmatrix}.
\]
It is integral by (4).
The Schur complement is \(-Y I_N/b^4\).
The central scalar \(Y\) has value \(b^4 l\) at the trivial character and \((1-\xi)^2\) at every other character, so it has a rational inverse.
The product of \(1-\xi\) at the latter characters is \(l\).
The triangular factorization and summed logarithms of [C1089](Yin_C_A1089_v1.md#a-higher-congruence-for-the-determinant) give (2).
For the sign, the function \((1+3\log x/(4\log b))/x\) on \(x\ge2\) is bounded by the same function at \(b=2\), which decreases there from \(7/8\).
All calculations use only the displayed congruence, centrality in the image and the exact order there.
They therefore apply after the indicated homomorphisms, with the same trace weights on the cyclic subgroup.
The nonzero kernel persists in any containing group by decomposition over right cosets.

## Current assessment

[Selected decision](#decision-reviewed-line-precision)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T13:31 |
| status | open |
| reason | The precision of line cancellation, the common finite presentation, and the consequences for finite orders require independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral congruences, groups, finite characteristic ranks and finite order specializations including the sign. |
| argument | [Argument](#argument) | Lifting the coordinates on lines, varying the grid, simultaneous moduli, Fourier estimates for the inverse and the logarithm. |
| dependency | [C686](Yin_C_A0686_v1.md#decision-reviewed-character-selection) | Finite free lift, representatives and valuation in cyclotomic splitting fields. |
| dependency | [C753](Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample) | Grid polynomials and the interpolation calculation. |
| dependency | [C754](Yin_C_A0754_v1.md#decision-reviewed-free-kernel) | Permitted omissions, independence of their words and the rectangular matrix calculation. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Full line geometry, original grid and metric argument. |
| dependency | [C756](Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Identification of the omitted words, cyclic order, quotient properties, stable finiteness and diagonal labels. |
| dependency | [C757](Yin_C_A0757_v1.md#decision-reviewed-universal-center) | Preserving the common cyclic subgroup in a finite presentation, stable finiteness on powers, and descent of ranks. |
| dependency | [C1089](Yin_C_A1089_v1.md#decision-reviewed-central-modular) | Powers of the central congruence and the triangular determinant calculation. |

### Decision reviewed-line-precision

| Field | Value |
| --- | --- |
| date | 2026-12-21T13:38 |
| status | proved |
| reason | Lifting the line coordinates retains cancellation modulo prime powers and the first power of the central difference. This includes the original C755 parameters at the prime two and the sign character. The modified common presentation handles all moduli. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral congruences, groups, finite characteristic ranks and finite order specializations including the sign. |
| argument | [Argument](#argument) | Lifting the coordinates on lines, varying the grid, simultaneous moduli, Fourier estimates for the inverse and the logarithm. |
| dependency | [C686](Yin_C_A0686_v1.md#decision-reviewed-character-selection) | Finite free lift, representatives and valuation in cyclotomic splitting fields. |
| dependency | [C753](Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample) | Grid polynomials and the interpolation calculation. |
| dependency | [C754](Yin_C_A0754_v1.md#decision-reviewed-free-kernel) | Permitted omissions, independence of their words and the rectangular matrix calculation. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Full line geometry, original grid and metric argument. |
| dependency | [C756](Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Identification of the omitted words, cyclic order, quotient properties, stable finiteness and diagonal labels. |
| dependency | [C757](Yin_C_A0757_v1.md#decision-reviewed-universal-center) | Preserving the common cyclic subgroup in a finite presentation, stable finiteness on powers, and descent of ranks. |
| dependency | [C1089](Yin_C_A1089_v1.md#decision-reviewed-central-modular) | Powers of the central congruence and the triangular determinant calculation. |
| review | [R1048](../audits/reviews/Yin_R_A1048_v1.md#finding) | Independent inspection of the full assertion, every step of the argument, the original grid bounds and the seven input decisions. |
