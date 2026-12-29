---
author: Yin
---

# Scaling for fractions on nested sets of cyclic poles

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The equal-order argument of [C2262](Yin_C_A2262_v1.md#statement) used a polynomial invertible at every pole.
Here this polynomial may vanish at any collection of the poles, provided it vanishes to the full order there.
The argument uses the two sides of the common denominator to remove the possible extra layer at these roots.
A scalar recurrence then follows by taking differences in just one exponent.

## Statement

Let \(G\) be a countable discrete group with a malnormal infinite cyclic subgroup \(H=\langle g\rangle\), so that \(H\cap xHx^{-1}=\{1\}\) for \(x\notin H\).
Write \(R=\mathbb C G\) for the group ring acting by regular left convolution and \(U\) for the affiliated algebra.
Take two affiliated units given by left fractions in this direction
\[
                        P=a(g)^{-1}b,\qquad Q=a(g)^{-1}d
\]
with \(b,d\in R\) and a monic polynomial \(a\) whose roots are roots of unity.
For every root \(\xi\) of multiplicity \(e\) suppose
\[
  b\notin(g-\xi)R,\qquad
  d\notin(g-\xi)R\quad\text{or}\quad d\in(g-\xi)^e R .               \tag{1}
\]
Thus all poles of \(Q\) are poles of \(P\) and the maximum orders agree at each shared pole, after passing to actual denominators as in C2262.
The pole orders are read over all cosets \(Hy\) of the left direction, with different witnessing cosets allowed.

Then
\[
                              P Q\ne\lambda Q P                      \tag{2}
\]
for each nonzero algebraic \(\lambda\) whose conjugates all have modulus greater than one or all have modulus less than one.
In particular the test excludes \(1/64\) and all nonzero rational multipliers of modulus different from one.
The statement allows interchanging the two members by inversion of the multiplier.
For squarefree denominators it covers all nested actual pole sets.
It leaves open the case of two overlapping sets with a pole exclusive to each member and the general determinant bounds.

## Argument

### Congruences and the regular part

Suppose for a contradiction that \(P Q=\lambda Q P\).
As in [C2262](Yin_C_A2262_v1.md#two-congruences-from-the-product), cancel common right factors at the roots of \(a\) by simultaneous conjugation.
Condition (1) persists.
Indeed the full poles persist at the surviving multiplicities by the right ideal argument there.
For a missing pole of \(Q\), if \(d=d'(g-\eta)\) and \(d\in(g-\xi)^e R\), then \(d'\) is still left divisible to order \(e\) if \(\xi\ne\eta\) and \(e-1\) if \(\xi=\eta\).
To see this on \(R/(g-\xi)^e R\), right \(g\) acts by invertible transports of the cosets \(Hy\), with finite orbit only at \(H\) by malnormality.
On the infinite orbits right \(g-\eta\) has zero kernel on finite vectors.
At \(H\) ordinary Laurent division gives the assertion.
If all poles disappear, use the ordinary exclusion of C2262.
Keep the same notation for the reduced data.

Write \(a=a_0 a_+\), taking the full primary factors at the missing poles of \(Q\) in \(a_0\) and those at the shared poles in \(a_+\).
The case \(a_0=1\) follows from C2262, while \(a_+=1\) is allowed in what follows.

At every root some coefficient of \(b\) on the cosets \(Hy\) is a unit in the corresponding local polynomial quotient.
After the right cancellations some coefficient of \(b\) or \(d\) on the cosets \(xH\) is a unit there.
The separated equations [C2262 (3)](Yin_C_A2262_v1.md#two-congruences-from-the-product) then give
\[
                  d=t b+a C=\lambda^{-1} b t+D a,\qquad C,D\in R,   \tag{3}
\]
where \(t\) is a polynomial in \(g\), zero modulo \(a_0\) and a unit modulo \(a_+\).
Indeed at a missing pole all the \(d^y\) of C2262 vanish in the local ring and (3) there forces all \(d_x\) to vanish too.
At a shared pole the same unit ratios as there apply.
In particular on the \(xH\) side \(b\) has full orders too, and \(d\) has the same pattern as on the \(Hy\) side.
The lift of the scaling relation to the integral module of C2262 is valid since the separation and Laurent cancellation there precede the use of nonzero ratios.

We can assume all conjugates of \(\lambda\) have modulus greater than one.
Otherwise take adjoints, then conjugate by \((a^*)^{-1}\) to put the two denominators back on the left.
The multiplier becomes \(\overline{\lambda}^{-1}\).
The right orders just proved give (1) after this change, and the two-sided pattern is unchanged after reflecting the poles by adjunction.
One can absorb Laurent units into the numerators when normalizing \(a^*\).
The same congruences apply for the transformed pair.

By (3), \(d\in a_0 R\cap R a_0\), so
\[
                            d=a_0 h+a_0 E a_0,\qquad
                                h\in\mathbb C H,\ E\in R .           \tag{4}
\]
Indeed off \(H\) each double coset is free on both exponents together by malnormality.
On it the intersection amounts to divisibility by a polynomial in the first variable and by the corresponding polynomial in the second, hence by their product in the Laurent polynomial ring.
On \(H\) take just one factor.

Choose \(p\) congruent to 1 modulo \(a_0\) and 0 modulo \(a_+\), and let \(p_+=1-p\).
Set \(q=p h/a_+\), a Laurent polynomial.
Then
\[
       p Q=q+T_1 a_0,\qquad
       (a Q a^{-1})p=q+a_0 T_2                                      \tag{5}
\]
for fixed \(T_1,T_2\in R\), by (4).

### Advancing in the smaller pole set

Use the integral bimodules \(M_i\) of [C2262](Yin_C_A2262_v1.md#an-integral-module-for-adjoining-a-cyclic-inverse), with scalars extended to \(\mathbb C\).
With the bracket convention there, put
\[
                        W_{n,m}=[Q^m P^n a^{-1}],\qquad z=\lambda^{-m},
                   \qquad n,m\ge0.
\]
We work with maps given by finite sums of fixed left and right group-ring multipliers with coefficients rational and regular at zero in \(z\).
The index \(n\) may enter those scalar coefficients.
For the one-step formulas below it enters only through nonnegative powers of \(\lambda^{-n}\), with denominators bounded away from zero for all sufficiently small \(z\), uniformly in \(n\).
The notation \(z E_n(z)\) specifies an exact factor.

For \(n\ge1\) set \(W=W_{n,m},\ U_0=W_{n-1,m}\).
The two ways of writing \(Q\) from (3) give [C2262 (6)](Yin_C_A2262_v1.md#a-recurrence-at-every-sufficiently-large-total-degree) in the order used here,
\[
 \begin{split}
         a W&=z b U_0,\qquad W a=U_0 b,\\
      t W-z\lambda^{-n} W t&=z(\lambda^{1-n} U_0 D-C U_0).
 \end{split}                                                        \tag{6}
\]
They also give
\[
 W_{n,m+1}=Q W_{n,m}
         =\lambda^{-n-1}W_{n+1,m}t+\lambda^{-n} W_{n,m}D,             \tag{7}
\]
where the first equality means the action on the module.

It follows that
\[
               p_+ W_{n,m}=z E_n(z) W_{n-1,m},\qquad
               a_0 W_{n,m}=z E'_n(z) W_{n-1,m}.                     \tag{8}
\]
For the first identity work modulo \(a(x),a(y)\) for left and right multiplication by \(g\).
On the local factors selected by \(p_+(x)\), \(t(x)-z\lambda^{-n}t(y)\) has an inverse regular at zero.
Multiply by the selector, extending by zero on the other factors.
Lift the resulting polynomial identity as in [C2268](Yin_C_A2268_v1.md#a-regular-recurrence-in-one-variable).
Explicitly the coefficient of \(t(x)-z\lambda^{-n}t(y)\) at zero can be chosen independent of \(y\).
Dividing the remaining polynomial first by \(a(x)\) then by \(a(y)\) therefore gives a factor \(z\) in the coefficient of \(a(y)\).
All terms after applying the identity to (6) thus have a factor \(z\).
The inverse is obtained by cofactors in fixed dimension with parameter \(z\lambda^{-n}\), so the asserted uniformity holds.
For the second identity use \(a_0 p\in (a)\) and the first.

Now split the output in (7) by \(p,p_+\).
The first part is \((q+T_1 a_0)W_{n,m}\) by (5).
For the other use the last expression of (7) and (8) at \(n+1\) in its first term.
We obtain
\[
 \begin{split}
            W_{n,m+1}&=D_n(z) W_{n,m},\\
            W_{n,m+1}-q W_{n,m}
                &=z\big(L_n(z)W_{n,m}+J_n(z)W_{n-1,m}\big)
                                  \qquad(n\ge1).                   \tag{9}
 \end{split}
\]
For the first equation keep \(T_1 a_0 W_{n,m}\) and \(p_+ W_{n,m}D\) as fixed multiplications.
For the second use both parts of (8).
The first equation also holds at \(n=0\).

### Bounding the layer uniformly

A separate argument is needed to keep the layer bound independent of \(n\).
Work modulo the subbimodule generated by \(W_{n-1,m},W_{n-1,m+1}\) for \(n,m\) sufficiently large.
The two classes \(W_{n,m},W_{n,m+1}\) are killed on the left and right by \(a\).
By (6) the only possible local factors in their support have roots of \(a_0\) on both sides.
Indeed \(t(x)-\lambda^{-n-m}t(y)\) can vanish on the pair of roots only when both values are zero, once \(n+m\) exceeds the finitely many coincidences of nonzero ratios.
The same is true with \(m+1\).
Thus left and right \(a_0\) kill both classes and left and right \(p\) act as the identity on them.

By (5), using left \(Q\) or moving the last \(Q\) past \(P^n\) before evaluation, we obtain in this quotient
\[
                    W_{n,m+1}=q W_{n,m}
                                =\lambda^{-n} W_{n,m} q .
\]
In the second comparison apply right \(p\) to \(W_{n,m+1}\) before taking classes.
This uses the ordinary factor \((a Q a^{-1})p\) in (5), so no right action of an inverse on the quotient is needed.
Similarly the first comparison uses left \(p Q\).
Comparing \(q(x)-\lambda^{-n}q(y)\) on the local factors for \(a_0\) leaves only pairs of zero values for large \(n\).
At these factors \(q(x)\) may be nilpotent, so we use a bounded number of steps.

Take \(l=\deg a_0\) and quotient instead by the subbimodule generated by \(W_{n-1,m+i}\), \(0\le i\le l\).
The preceding comparison works for each successive pair.
On the possible surviving factors \(q(x)^l=0\), hence \(W_{n,m+l}=0\) in this quotient.
Choose \(N\) beyond all fixed thresholds, and put \(W_{N,N}\) in some \(M_j\).
The first recurrence in (9) puts all \(W_{N,m}\), \(m\ge N\), in the same \(M_j\).
The bounded-step reduction just proved then gives
\[
                        W_{n,m}\in M_j
                   \quad(n\ge N,\ m\ge N+l(n-N)).                   \tag{10}
\]

### Differences in the second exponent

Write \(S\) for forward shift in \(m\).
Choose a monic polynomial \(f\) of positive degree annihilating the class of \(q\) modulo \(a_0\), for example the characteristic polynomial of multiplication.
Then
\[
           (f(S)W)_{n,m}
                =z\big(K_n(z)W_{n,m}+K'_n(z)W_{n-1,m}\big)          \tag{11}
\]
for \(n\ge1\).
Indeed \(f(S)-f(q)\) factors through \(S-q\), with \(q\) acting on the left.
Apply (9) to this difference and (8) to the multiple of \(a_0\).
Use the first recurrence of (9) to remove any remaining forward shifts of the inputs.

For \(b'\ge1\) set \(f_{b'}(x)=\prod_{l=0}^{b'-1} f(\lambda^l x)\).
We have
\[
             (f_{b'}(S)W)_{n,m}
                     = z^{b'}\sum_{l=0}^{b'} R_{n,b',l}(z) W_{n-l,m}
                               \qquad(n\ge b') .                    \tag{12}
\]
Here and in (11) use sufficiently large \(m\).
For induction apply \(f(\lambda^{b'} S)\) to (12).
After factoring out \(z^{b'}\), the maps at the finitely many shifts have arguments \(\lambda^{-j}z\), with the dilations of the shift polynomial cancelled by those of \(z^{b'}\).
Take the constant term of each map in \(z\).
The resulting sums use (11) at \(n-l\) and gain a factor \(z\) when \(n\ge b'+1\).
Every remaining difference of maps also has a factor \(z\).
Apply (9) again to remove forward shifts.
This proves (12), with maps regular at zero for each fixed \(b'\) and \(n\).

### Arithmetic through the levels

Use the field generated over \(k=\mathbb Q(\lambda)\) by the fixed scalar data, a transcendence basis \(s\) and multiplication matrices over \(k(s)\) as in [C2265](Yin_C_A2265_v1.md#bounds-for-the-next-quotient).
For each embedding of \(k\) choose a small closed polydisk in the parameters with all branches of a power basis generator defined and distinct, avoiding the fixed scalar denominators.
Use the point case if there are no parameters.
In particular keep all the inverses of \(t\) on the selected local factors bounded.
Under every embedding \(|\lambda|^{-1}\le\alpha<1\) for some common \(\alpha\).
Thus the first map in (9) has fixed finite group support and bounded scalar coefficients uniformly in \(n\) and large \(m\) throughout these specializations.
Indeed the only variable inverse in (8) has parameter \(z\lambda^{-n}\), which tends uniformly to zero at a regular point.
For (12) one needs only fixed \(n,b'\), so the maps there are bounded for large \(m\) as well.
All these identities specialize on coordinates by the same polynomial reduction in a power basis as in C2265.
This uses no persistence of operator kernels under specialization.

Descend through the levels \(i=j,\ldots,0\) of the adapted integral bases in (10), setting \(M_{-1}=0\).
Assume that above the current level the coordinates for each sufficiently large fixed \(n\) eventually use fixed finite support as \(m\) increases.
Assume also that on these levels all specialized coordinates are bounded by \(C(n)C_0^m\) for a rate independent of the fixed \(n\).
Both assertions are vacuous at the first step.
The first equation of (9) gives the same kind of exponential bound at the current level \(M_i/M_{i-1}\).
In fact the diagonal action there is by bounded sums of permutations.
The contributions from above use finitely many translates of fixed basis lifts for each \(n\), at the already established exponential rate.
The supremum norm thus satisfies a one-step bound by a fixed constant times the preceding norm plus \(C'(n)C_0^m\).
Iteration gives a bound \(C''(n)C_1^m\) with rate independent of \(n\).

For every fixed \(b'\) and all sufficiently large fixed \(n\), all the indices \(n-l\) in (12) have these bounds and finite support above level \(i\).
The input vectors lie in \(M_j\) for all sufficiently large \(m\) by (10).
Projecting (12) to the current level bounds every specialized coordinate of the left side by
\[
                             C(n,b') C_1^m\alpha^{b'm}.
\]
The finite maps applied to the higher lifts change only the prefactor, even though their support may depend on \(b'\).
As in [C2268](Yin_C_A2268_v1.md#arithmetic-and-finite-support), use the original product expressions to clear the multiplication matrices for the same coordinates.
They require only a fixed polynomial denominator raised to \(m+n+O_{b'}(1)\), and the degrees are bounded by a fixed constant times this expression, because every inverse denominator uses an integral operation and fixed scalar coefficients.
Consequently the bounded Vandermonde change of basis, polynomial denominator clearing and Cauchy estimates followed by translation of centers cost at most an exponential in \(m\) with rate independent of \(n,b'\).
First take \(b'\) large enough to dominate this rate and \(C_1\), then take \(n\) sufficiently large for all the inputs at \(n-l\), then \(m\) sufficiently large.
Every coefficient of the cleared matrix polynomials has modulus less than one at every embedding, so its integer norm forces it to vanish.

Thus \(f_{b'}(S)\) annihilates the coordinates on this level for each sufficiently large fixed \(n\) and all sufficiently large \(m\) depending on \(n\).
Its leading coefficient is nonzero.
Those late coordinates use the finite union of the supports on a fixed starting block for that \(n\), completing the induction.
Increase \(b'\) to a common value by divisibility and take sufficiently large \(n\) and then \(m\).
Now \((f_{b'}(S)W)_{n,m}=0\) in the module.
The image in \(U\) gives \(f_{b'}(Q)Q^m P^n a^{-1}=0\).
This makes the unit \(Q\) algebraic, whereas similarity to \(\lambda Q\) would make its minimal polynomial have a nonempty finite set of nonzero roots invariant under multiplication by \(\lambda\).
The contradiction proves (2).

## Current assessment

[Selected decision](#decision-reviewed-nested-poles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:29 |
| status | open |
| reason | Independent verification is pending for the full-order cancellations, the layer bound and the differences in the second exponent. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scaling obstruction for nested cyclic pole sets with equal maximum orders at all shared poles. |
| argument | [Argument](#argument) | Cancellation, the two local parts, one-step and bounded-step reductions, scalar differences and arithmetic descent. |
| dependency | [C2262](Yin_C_A2262_v1.md#decision-reviewed-equal-cyclic-poles) | Equal and ordinary cases, Laurent separation, lift, integral inverse module, permutation quotients and the calculation of the two product orders. |
| dependency | [C2265](Yin_C_A2265_v1.md#decision-reviewed-cyclic-shifts) | Arithmetic on a fixed line of exponents with uniform exponential rate, including the original word bound and specialization. |
| dependency | [C2268](Yin_C_A2268_v1.md#decision-reviewed-diagonal-cyclic-poles) | Local polynomial inversion with a vanishing right coefficient, iteration with regular maps and estimation on successive quotients. |

### Decision reviewed-nested-poles

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:33 |
| status | proved |
| reason | Comparison on the missing poles bounds the number of layers. The recurrence along the smaller pole set then forces a polynomial relation. Independent review confirms both orientations and the multiplicity hypotheses. The opening sentence now states the contradiction hypothesis explicitly. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scaling obstruction for nested cyclic pole sets with equal maximum orders at all shared poles. |
| argument | [Argument](#argument) | Cancellation, the two local parts, one-step and bounded-step reductions, scalar differences and arithmetic descent. |
| dependency | [C2262](Yin_C_A2262_v1.md#decision-reviewed-equal-cyclic-poles) | Equal and ordinary cases, Laurent separation, lift, integral inverse module, permutation quotients and the calculation of the two product orders. |
| dependency | [C2265](Yin_C_A2265_v1.md#decision-reviewed-cyclic-shifts) | Arithmetic on a fixed line of exponents with uniform exponential rate, including the original word bound and specialization. |
| dependency | [C2268](Yin_C_A2268_v1.md#decision-reviewed-diagonal-cyclic-poles) | Local polynomial inversion with a vanishing right coefficient, iteration with regular maps and estimation on successive quotients. |
| review | [R2237](../audits/reviews/Yin_R_A2237_v1.md#finding) | All pole orders and both orientations, the uniform layer, the single-index differences and the specialization bounds. The opening now writes the equality used throughout the reviewed proof. |
