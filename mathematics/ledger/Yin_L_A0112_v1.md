---
author: Yin
---

# What survives at one singular pencil and what finite rank tests can miss

The main agent for Yin explored [S54](../strategies/Yin_S_A0054.md#route) for [A0009](../tasks/Yin_T_A0009_v1.md#contract) on 20 December 2026 UTC.
The two tests asked how much information one singularity can return, and how much of that information is needed to tell a division rank from a fractional extreme rank on a marked algebra.
This account retains the intermediate calculations and the choices between them.
The independent checks of [C832](../audits/reviews/Yin_R_A0786_v1.md#finding) and [C833](../audits/reviews/Yin_R_A0787_v1.md#finding) cover the adopted proofs there.
They do not certify the alternative degree calculation below.

## From a first derivative to the full chain

Write \(R_\epsilon=\epsilon(D_A+i\epsilon I)^{-1}\) in the [dilation convention of C832](../claims/Yin_C_A0832_v1.md#statement).
For \(\|B\|<1\) expansion of the inverse under integral (7) of that claim gives
\[
 F_\epsilon(A+\epsilon B)-F_\epsilon(A)
 =\tfrac12\Re\sum_{j\ge1}\frac{(-1)^{j+1}}j
             \mathrm t_{n+m}\big((D_B R_\epsilon)^j\big).
\]
On each smaller ball this is normally convergent in the real variables.
It explains the factor two in the complex Hessian and why zero rows can read the entire joint law of kernel entries.
The adopted resolvent proof works on arbitrary norm balls and does not subtract singular logarithms.

For a polynomial \(A(t)\), reversal of the order of coefficient slots on both sides takes \(T_p(A^*)\) to \(T_p(A)^*\).
The dilation nullity is therefore \(2b_p(A)+p(m-n)\).
The proof in [C832](../claims/Yin_C_A0832_v1.md#the-first-surviving-coefficient) instead retains both initial spaces and the first surviving coefficient as a self-adjoint relation.
That supplies the finite change at the critical scale, which the number \(b_p\) alone would miss.

## The degree test and its limitation

Initially take \(h=uv^{-N}\), a unitary with one prescribed atom at one in a size \(d\) model over an auxiliary free group.
Use the diagonal, Fourier conjugation and universal unitary product of [C833](../claims/Yin_C_A0833_v1.md#a-four-by-four-realization) with \(d-1\) continuous diagonal entries.
For a fixed matrix size bound one can choose \(d\) so every full square affine pencil of that bounded size has some nonsingular substitution of size \(d\).
Indeed the coefficient sets where some such substitution at size \(d'\) is nonsingular are Zariski open.
Their union over \(d'\) is the full locus by [the homogeneous test and dehomogenization](../claims/Yin_C_A0833_v1.md#free-ranks-and-substitutions).
The union has a finite subcover by Noetherianity, and block repetition gives a common multiple for all the finitely many sizes.

On scalar specialization, up to simultaneous conjugation the pair ranges over the unitary locus with \(\det(U-V^N)=0\).
These points are dense in that complex hypersurface in the Zariski topology.
On the invertible locus set \(H=UV^{-N}\).
A generic such \(H\) is diagonalizable with a simple eigenvalue one.
A conjugating matrix, its remaining diagonal entries and \(V\) can be varied through unitaries and phases, Zariski dense by the exponential-coordinate argument and the one-variable identity theorem.
The hypersurface is irreducible since translation by \(V^N\) in the \(U\) variable reduces to the usual irreducible determinant.
Here rank at most \(d-1\) is the image of products through dimension \(d-1\), and the determinant vanishes simply at rank \(d-1\).
The degree in \(V\) is \(Nd\).
Consequently a nonzero blow-up determinant for a size \(b<N\) affine pencil, of degree at most \(bd\) in \(V\), cannot vanish identically on this hypersurface.
Free substitution gives the claimed test in the auxiliary model.
It still gives an atom on the group word \(uv^{-N}\).

Using the circle automorphism \(f_0(z)=(z+a)/(1+a z)\), \(0<a<1\), changes the equation to
\[
 \det\big(U(I+aV)^N-(V+aI)^N\big)=0.
\]
The same calculation applies on the open set where the denominators and both matrices are invertible.
There are no extra factors from the removed divisors.
Indeed at \(U=0\) the determinant is \((-1)^d\det(V+aI)^N\), and the top homogeneous term in \(U\) is \(\det U\det(I+aV)^N\).
This also rules out a factor \(\det U\) by the constant term.
The leading degree in \(V\) is \(Nd\).
The circle factor now avoids a word atom by the two-variable scalar specialization and special-unitary tests in [C833](../claims/Yin_C_A0833_v1.md#diffuse-words-of-arbitrary-length).

For a separate moment bound \(R\) one can choose diagonal entries \((s+a_i)/(1+\bar a_i s)\) on diffuse coordinates with
\(\sum_{i=2}^d a_i^j=-1\) for \(1\le j\le R\) and \(|a_i|<1\).
At step \(j\) use sufficiently many identical orbits of the \(j\)-th roots of a common complex number of modulus less than one.
Their lower positive power sums vanish and their \(j\)-th sum can be any prescribed correction.
Additional zero parameters allow every sufficiently large \(d\).
This was a way of enforcing short moment tests alongside generic substitutions.
Its visible loss \(1/d\) can shrink as the complexity bound grows.

## Why the selected comparison changes the problem

The replacement \(f(z)=z f_0(z)\) is a Haar unitary on a Haar circle and has positive frequencies.
With the four-dimensional auxiliary model one now gets exact Haar laws for every short nonidentity word.
[Balancing](../claims/Yin_C_A0833_v1.md#uniformity-in-the-coefficients) uses a fixed denominator independently of the size of the test, so no increasing blow-up size is necessary.
[Rotation and specialization](../claims/Yin_C_A0833_v1.md#rotating-the-atom-while-retaining-ranks) preserve the whole comparison, distribute the atoms to control the operator norm and reunite them by a rational power with total kernel trace \(1/4\).
The standard trace on the free group is changed.
[C834](../claims/Yin_C_A0834_v1.md#statement) tests the two vertex traces, the common edge, the ambient trace and the reduced continuity distinction separately.

Thus the real obstruction in this experiment is a missing constraint on all mixed words together.
The construction is inapplicable if one imposes the full canonical trace.
That distinction is essential before using any of these observations on [A0004](../tasks/Yin_T_A0004_v2.md#contract).
