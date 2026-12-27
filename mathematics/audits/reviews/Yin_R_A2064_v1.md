---
author: Yin
---

# Realizing the residue of an analytic function of ranks

## Finding

At 2026-12-27T15:10 UTC I independently reviewed for Yin the entire statement and argument of [C2096 v1, initial decision of 2026-12-27T15:07 UTC](../../claims/Yin_C_A2096_v1.md#decision-initial).
I find (1) proved with the stated order of choices, including the assertions on unused variables, constants, group operations and the conditional supply of projections.
The conclusion concerns the union of rank monoids and leaves the deletion question in the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) undecided.

I worked as an isolated agent with no role in proof development.
I formed my findings from the fixed text, the contract and the necessary mathematical inputs before consulting the selected dependency decisions and their reviews.
I received no development discussion, author defense or prior verdict on this candidate.

### Actual ranks before scaling

Right cosets give copies of the subgroup representation, preserving the trace at the identity, affiliated inverses and ranks.
Finite products and block sums thus allow addition even when the groups witnessing the residues differ.
In \(J*\mathbb Z\) with \(J\) nontrivial the cyclic factor meets the size condition in C1985 (5).
For a matrix of rank \(k+u\), with \(k\) integral and \(0\le u<1\), comparison on \(k\) unconstrained inputs gives a rational column matrix \(W\) of rank \(k\) in its range.
For \(k>0\) the Gram inverse in \(W(W^*W)^{-1}W^*\) is rational by scalar elimination, so projecting away these columns leaves rank \(u\).
Comparison on one unconstrained input and then on the adjoint of the resulting column gives a scalar of that rank, as in C2011.
Zero needs only the zero scalar, which also handles trivial \(J\).
Adjoints preserve the division closure, and \(t/(1+t)\) applied to \(x^*x\) retains exactly its support by an allowed inverse.

Independent factors let each prescribed rational mass be cut from the remaining projection by the corresponding conditional probability.
All such probabilities are in \(L\), and the terminal part can be the remainder itself.
A further independent projection multiplies the actual rank by its trace, since the range support of the tensor product is the tensor product of the range supports.
Scaling a residue directly could change the answer by a noninteger.

### Word detection and interval traces

The shift coordinate in \(g_w\) records the length, and the lamp entries in increasing positions recover the letters in reverse order, including zeros.
The finite bilinear sum is invariant under simultaneous left translation since \((cb)^{-1}(ca)=b^{-1}a\).
Its antisymmetrization on the first array at \(g_w\) and the second at the identity gives exactly (2), including the empty word.
The two array orbits and the independent central generator generate the kernel of the projection to the shift and lamp group.
This kernel is torsion-free with central cyclic subgroup and free abelian quotient.
The quotient group \(\mathbb Z\wr\mathbb Z\) is finitely generated, torsion-free and solvable, giving the same properties for the extension.
No enumeration of the set of words is required.

With \((t\xi)_j=\xi_{j-1}\), \(B_0\) tests the preceding edge and \(E\) the current one.
The lamp spectral variables commute by their separate factors and sites, with product law, and every nonzero total shift has zero trace.
This identifies the bounded trace calculations with the expected origin diagonal, including spectral projections by functional calculus.
Writing \(l=|w|\), the normalization checks are
\[
 \sum_{|w|=l}\mu(w)=\gamma^2(1-\gamma)^l,\qquad
 \sum_w\mu(w)=\gamma,\qquad
 \sum_w(|w|+1)\mu(w)=1.
\]
Thus almost surely the origin belongs to a finite interval, and likewise every site by countability.
Translating the possible origin positions to a common start sums their nonnegative diagonal contributions to the full block trace once.
Conditionally on the letters the tested weights are independent across sites, even for repeated letters, and the terminal weight is one.

The projections onto sites in intervals of \(l+1\) vertices are finite sums of translated cut patterns for each \(l\).
They reduce both shifts \(S,SY\) and sum strongly to the identity.
On each such projection the inverses of the two differences from the identity are the finite sums of powers through degree \(l\).
These give the affiliated inverses by truncating the interval lengths.
Between the start and end only degree \(l\) survives, yielding \(g_w\) and \(g_w\) times the product of weights, both bounded by one in norm.
Consequently \(UyU^*\) acts at the end by \(a=g_w y g_w^{-1}\).
For a selected word \(az-za=(d-1)za\) is injective since an invariant square-summable vector on an infinite \(d\)-orbit vanishes.
Off that set the difference is zero.
The resulting rank is one per selected block with nonzero product, giving (3).

For (4) the initial diagonal has rank \(3(l+1)\) plus the number of nonzero weights on the interval.
Its image has full coordinates except for \(A_1\) at zero weights.
Propagation determines all coordinates from the terminal quadruple, which the endpoint equations force to be
\[
                     (v,av,zv,azv),\qquad (az-za)v=0.
\]
Before restricting to the initial image, the complement in the detector leaves \(v\) free precisely on \(\Lambda\).
Any missing \(A_1\) coordinate forces \(v=0\) because the transports are unitary.
For a word in \(\Lambda\) with all weights nonzero, the parametrization by \(v\) and extraction of the terminal coordinate give bounded inverse maps on that block, hence a loss of dimension one.
This also holds for \(l=0\), when both endpoint tests act at the same vertex.
The initial contribution per site is \(3+\Pr(Y\ne0)=3+\gamma+\rho+p\sum_i u_i\), and the expected loss per site is \(\sum_{w\in\Lambda}\mu(w)u(w)\).
Their difference gives (4) without a uniform inverse bound on positive weights or a rational projection onto their support.

### Signs, countability and convergence

The sorted nonzero prefix and trailing zero count distinguish every pair \((\alpha,j)\).
Binary expansion supplies every normalized magnitude in \([0,2]\), using all digits for two.
Thus the two signs give (6), and absolute convergence follows from \(\sum_\alpha p^{|\alpha|}=(1-p)^{-s}\).
Only two word groups are needed for a whole coefficient sequence.

Rational boxes, rational substitutions, parameters \((N,L_0,b)\in\mathbb N^2\times\mathbb Z^s\) and coordinate indices form countable choices for each function.
The lists include the fractional parts of constants even when all coordinates are fixed.
Local independence permits rational substitutions within one box containing the given point.
For the remaining variables a smaller neighborhood has all partial derivatives between positive constants \(m\) and \(M\).
Absolute convergence at radius \(2R\) bounds the weighted sum of translated coefficients at radius \(R\) by the same constant \(C\), since each center displacement is at most \(R\).
With \(d=|\alpha|\ge2\) and \(\lambda=L_0/N^2\),
\[
 \frac{|h_\alpha|}{p^d}\le
 \frac{C}{L_0(Rp)^2}(NRp)^{2-d}.
\]
Choosing \(L_0\) for degree two and then \(N\) large controls all degrees at once.
The floor choice works for negative coordinates as well, gives \(b/N\) in the box and \(r\) inside the translated Taylor polydisk, and makes \(0<\lambda\le1\).
The last entries of (7) lie between \(m/N-L_0p/N^2\) and \(M/N\), hence in \((0,1)\) eventually.
These choices only select previously listed data.

For \(u_i=Nr_i-b_i\), the actual scalar rank \(u_i\) is available because \([u_i]=N[r_i]\).
In the scaled sum the linear correction cancels \(\lambda p u_i\) and the constant projection cancels \(\lambda(3+\gamma+\rho)\) modulo integers.
What remains is the Taylor sum at \(b/N\) evaluated at displacement \(u/N\).
The final Schur border adds only the integer size of its invertible denominator.
Each realization uses only finitely many of the listed groups and finitely many allowed operations.
Torsion-freeness follows from direct products, free product normal form and projection to the shift in the wreath product.
Finite generating sets combine in the first two cases and one lamp generating set together with the shift suffices in the third.

### Source coverage

I found the sources adequate for these uses.
I checked the five selected decisions below against their relevant arguments and independent findings [R201 v2](Yin_R_A0201_v2.md#all-real-nullities), [R1952](Yin_R_A1952_v1.md#finding), [R1978](Yin_R_A1978_v1.md#finding), [R2057](Yin_R_A2057_v1.md#finding) and [R1991](Yin_R_A1991_v1.md#finding).
In particular a failure of integrality restricts to finite support, and C248 v2 part 2 supplies a single finitely generated torsion-free group for the entire countable \(L\), with projections already over the rational-coefficient division closure.
I used the recorded checks of upstream inputs without a fresh audit of their original publications.
The changes to the word detector, weighted shifts, four-column system and analytic scaling were checked here independently.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2096 v1 statement](../../claims/Yin_C_A2096_v1.md#statement) | All quantifiers of (1), ignored variables and constants, group operations and the conditional projection assertion. |
| [Finding](#finding) | [C2096 v1 argument](../../claims/Yin_C_A2096_v1.md#argument) | Whole argument through (2)–(7), including actual ranks, endpoint dimensions, signed coefficients, countable preselection and convergence. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Part 2 for simultaneous traces on one finitely generated torsion-free group under failure of complex strong Atiyah. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur border, Gram inversion and comparison (5) with a free cyclic factor. |
| [Finding](#finding) | [C2011 v1](../../claims/Yin_C_A2011_v1.md#decision-reviewed-opposite-derivatives) | Fractional scalar rank and positive contraction, with the rescaling argument adapted to analytic series. |
| [Finding](#finding) | [C2090 v1](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Bilinear central extension, transport of endpoint equations and stationary block traces, rechecked for two arrays and four inputs. |
| [Finding](#finding) | [C2024 v1](../../claims/Yin_C_A2024_v1.md#decision-reviewed-many-changes) | Independent lamp observations and affiliated interval inversion, rechecked for the two shifts with letter coefficients. |
