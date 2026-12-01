---
author: Yin
---

# Coupled natural and dual tests and coefficient-field exclusions for Gardam three-term supports

## Statement

Let \(\Gamma\), its type kernel \(H\), and its faithful degree-three representation \(\rho:H\to D^\times\) be as in [C_A0108](Yin_C_A0108_v1.md#statement).
For distinct \(1,u,v\in H\), put \(U=\rho(u)\), \(V=\rho(v)\), \(Z=(U-1)^{-1}(V-1)\) and \(Z^\vee=(U^{-1}-1)^{-1}(V^{-1}-1)\).
A nonzero finite annihilator on either side of an exact three-term row in characteristic zero or two requires the reduced characteristic polynomials of \(Z\) and \(Z^\vee\) to be the same member of \(\{t^3+t+1,t^3+t^2+1\}\).
Equivalently, under condition 1 of [C_A0110 v1](Yin_C_A0110_v1.md#statement), the scalar \(\lambda\) in the cubic identity and trace formula below must vanish.
The earlier common-norm condition follows from that earlier condition 1; independence of the new compatibility test from the earlier adjoint determinant test is not asserted.

In characteristic two, the coefficient field of such a row with a finite annihilator contains \(\mathbb F_8\).
In characteristic zero, the field \(K_0\) generated over \(\mathbb Q\) by the normalized row coefficients is a number field and every place above two has residue degree divisible by three.
Thus \(3\mid[K_0:\mathbb Q]\); for an annihilator of finite support \(B\), also \([K_0:\mathbb Q]\le |B|^2\).
Consequently coefficients lying, up to a common nonzero scalar, in a number field with one place above two of residue degree not divisible by three admit no finite annihilator on either side.
In particular this holds when the degree of that number field over \(\mathbb Q\) is not divisible by three.
These conclusions concern finite algebraic annihilators, not arbitrary regular Hilbert-space kernels.

## Argument

### The input and the dependence of the existing tests

Write \(H=\ker(d:\Gamma\to C_3)\), where \(\Gamma\) is the Gardam group.
Let \(1,u,v\) be distinct elements of \(H\), and let \(U=\rho(u)\), \(V=\rho(v)\) be their faithful lifts into the degree-three division algebra \(D\) over \(K=\mathbb F_2(s)\).
They have reduced norm one.
Put \(F(h)=\operatorname{Nrd}(\rho(h)-1)\) and \(Z=(U-1)^{-1}(V-1)\).

[C_A0110](../claims/Yin_C_A0110_v1.md#statement) gives three necessary conditions for a finite zero product with this exact left support in characteristic zero or two.
Its condition 2 is already a consequence of condition 1, rather than an independent constraint: the two possible irreducible cubics have value one at zero and one, so \(\operatorname{Nrd}(Z)=\operatorname{Nrd}(1-Z)=1\), and the factorizations of \(V-1\) and \(U-V\) give the three equal norms.
The adjoint determinant condition uses another representation and is not proved redundant here.

### A common cubic for the natural and dual representations

Work first in characteristic two.
Suppose \(a+bu+cv\), with \(abc\ne0\), has a nonzero finite annihilator on either side.
The residual-two-group twisting argument in [C_A0110](../claims/Yin_C_A0110_v1.md#finite-annihilators-and-reduction-of-coefficients) makes every finite-dimensional representation of this row singular.
The trivial representation gives \(a+b+c=0\).
Put \(r=b/c\), so \(r\ne0,1\).
Use the splitting representation \(\pi(h)=M(\rho(h))\) over \(\bar k(s)\), where \(\bar k\) is an algebraic closure of the coefficient field containing \(\mathbb F_8\); in the determinant displays below the elements of \(D\) denote these matrices, and \(r\) acts as a scalar.
The natural splitting representation gives
\[
 \det\big(r(U-1)+(V-1)\big)=0,
\]
where determinants mean reduced norms, or equivalently determinants after the specified splitting.
As in C_A0110, the reduced characteristic polynomial \(p_Z\) is exactly the minimal polynomial of \(r\) over \(\mathbb F_2\), and is one of
\[
 t^3+t+1,\qquad t^3+t^2+1.
\]

Define the contragredient representation by \(\pi^\vee(h)=\pi(h)^{-\mathsf T}\), which is a homomorphism in the original group order.
Its row is also singular.
Taking its transpose gives
\[
 \det\big(r(U^{-1}-1)+(V^{-1}-1)\big)=0.
\]
Set \(Z^\vee=(U^{-1}-1)^{-1}(V^{-1}-1)\).
The same irreducibility argument in \(D\) shows that
\[
                    p_{Z^\vee}=p_Z.                    \tag{1}
\]
Both cubics must be selected by the same coefficient ratio \(r\).
Checking separately that each belongs to the two-element list loses this compatibility condition.
An original characteristic-zero finite zero product reduces at a place over two with all three coefficients retained by [C_A0101](../claims/Yin_C_A0101_v1.md#statement), so it also requires (1) for the same actual \(u,v\).
This reasoning applies to left annihilators as well as right annihilators.

### One scalar comparison of the two cubic pencils

Define homogeneous cubics over \(K\) by
\[
 f(x,y)=\operatorname{Nrd}\big(x(U-1)+y(V-1)\big),\qquad
 f^\vee(x,y)=\operatorname{Nrd}\big(x(U^{-1}-1)+y(V^{-1}-1)\big).
\]
Their values agree at \((1,0)\) and \((0,1)\), since \(\operatorname{Nrd}(U)=\operatorname{Nrd}(V)=1\).
Their values also agree at \((1,1)\), because
\[
 U^{-1}+V^{-1}=U^{-1}(U+V)V^{-1}.
\]
Consequently their difference, which is also their sum in characteristic two, has the form
\[
               f(x,y)+f^\vee(x,y)=\lambda xy(x+y)       \tag{2}
\]
for one \(\lambda\in K\).
Indeed the coefficients of \(x^3\) and \(y^3\) vanish, and evaluation at \((1,1)\) makes the two remaining coefficients equal.
The common root \(r\ne0,1\) forces \(\lambda=0\).
Conversely, assuming condition 1 of C_A0110, \(\lambda=0\) implies (1): the two cubics have the same nonzero leading coefficient \(F(u)\), and division by that coefficient gives their reduced characteristic polynomials.

There is a trace formula that uses only the same actual group words.
Write \(t_h=\operatorname{Trd}(\rho(h))\).
For a norm-one element \(W\) of a degree-three algebra in characteristic two, Cayley--Hamilton gives
\[
 \operatorname{adj}(W-1)=W+W^{-1}+(\operatorname{Trd}(W)+1)I.
\]
The coefficient of \(x^2y\) in \(f\) is \(\operatorname{Trd}(\operatorname{adj}(U-1)(V-1))\).
Expanding this expression and its inverse-pair analogue yields
\[
 \lambda=F(uv)+F(u^{-1}v)+F(u)+F(v)
              +t_u t_v+t_{u^{-1}}t_{v^{-1}}.            \tag{3}
\]
Here reduced trace is cyclic, so the two mixed inverse traces combine as \(F(u^{-1}v)\).
Under the common-norm condition \(F(u)=F(v)=F(u^{-1}v)=q\), equation (3) becomes the necessary equality
\[
                  F(uv)=q+t_u t_v+t_{u^{-1}}t_{v^{-1}}. \tag{4}
\]
Failure of (4), together with condition 1, excludes every finite annihilator on either side, with no bound on its support.
The argument has not established that (4) is independent of the adjoint determinant condition.
Thus (4) is a coupled necessary test, not yet a demonstrated enlargement of the excluded group supports.

### A coefficient-field exclusion at every right-support size

In characteristic two, existence of a finite annihilator for the three-term row above forces its coefficient field to contain \(\mathbb F_8\): the same ratio \(r=b/c\) has an irreducible cubic minimal polynomial over \(\mathbb F_2\).
In particular there is no such zero product over \(\mathbb F_{2^m}\) when \(3\nmid m\).
This applies to arbitrary distinct \(1,u,v\in H\), including the common character kernel \(\ker(d,\psi)\), and arbitrary finite support on the other side.

Now suppose a three-term row with complex coefficients has a finite annihilator.
Normalize its coefficients and let \(K_0\) be the number field they generate, whose existence and algebraic-unit property follow from C_A0101.
For every finite place \(w\mid2\), C_A0101 supplies a nonzero reduced zero product with all three left coefficients nonzero.
The preceding characteristic-two argument forces the residue field \(\kappa(w)\) to contain \(\mathbb F_8\), and hence
\[
                       3\mid f_w,
             \qquad f_w=[\kappa(w):\mathbb F_2].        \tag{5}
\]
Therefore
\[
             3\mid[K_0:\mathbb Q],
             \qquad [K_0:\mathbb Q]\le |B|^2          \tag{6}
\]
for any finite support \(B\) of an annihilator, using
\([K_0:\mathbb Q]=\sum_{w\mid2}e_w f_w\) and the C_A0101 degree bound.
Only divisibility of the residue degrees is asserted; the residue fields need not equal \(\mathbb F_8\).

Consequently, if the three coefficients lie, up to a common nonzero scalar, in a number field \(L\) having even one place over two with residue degree not divisible by three, the row has no nonzero finite annihilator on either side.
To justify using the possibly larger field \(L\), its normalized row field \(K_0\) is a subfield of \(L\), and the residue degree of the place below divides that of the chosen place of \(L\).
Equivalently one can scale a finite kernel vector over \(L\) at that place and apply the same reduction, since the finite matrix rank condition descends to its coefficient field.
In particular the exclusion holds when \([L:\mathbb Q]\) is not divisible by three.

These are finite algebraic annihilator statements.
They do not assert injectivity on the full regular Hilbert space, and do not cover three labels with differing types merely by the present normalization.
The [analytic criterion in C_A0109](../claims/Yin_C_A0109_v1.md#statement) remains the separate source for its stronger Hilbert-space conclusions.

### Remaining comparison and next decision

The first condition of C_A0110 and the common cubic (1) can be checked in the faithful degree-three model without an unbounded right-support search.
The unresolved strategic comparison is whether its eight-dimensional adjoint identity already forces \(\lambda=0\) on actual pairs \(\rho(u),\rho(v)\).
A formal matrix counterexample to that implication would only identify information lost by an abstract argument; it would not supply a pair of words in \(\Gamma\).
No such counterexample or actual pair satisfying all earlier tests has been constructed in this argument.
If the identity follows from the existing tests, use (4) only as a cheaper necessary calculation and seek an input not contained in those tests.
If an actual pair passes C_A0110 and has \(\lambda\ne0\), (4) gives an additional support exclusion uniformly over the opposite finite support.
Neither outcome would resolve unrestricted A0002 without further argument.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T17:42 |
| status | open |
| reason | The fixed candidate argument is retained for separate proof inspection; no acceptance is selected yet. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The precise conditional estimates and exclusions above. |
| argument | [Argument](#argument) | The complete candidate derivations and their scope limitations. |

### Decision reviewed-coupled-cubics

| Field | Value |
| --- | --- |
| date | 2026-12-01T17:49 |
| status | proved |
| reason | Independent review verifies the common cubic, trace comparison and finite-annihilator coefficient-field exclusions at the stated support scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The entire stated result, including its hypotheses and scope limits. |
| argument | [Argument](#argument) | The complete derivations and examples in this fixed version. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0250_v1.md#whole-finding) | Exact statement, entire argument and necessary dependency interfaces. |

## Current assessment

[Selected decision](#decision-reviewed-coupled-cubics)
