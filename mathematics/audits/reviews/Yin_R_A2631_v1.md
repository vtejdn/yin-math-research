---
author: Yin
---

# The first positive logarithmic Mahler measure at coordinate width one

## Finding

At 2026-12-31T01:47 UTC I independently reviewed the entire statement and argument of [C2649 v1](../../claims/Yin_C_A2649_v1.md#statement).
For every nonzero integral Laurent polynomial of coordinate widths at most one, the proof excludes \(0<m(f)<\mu=m(1+x+y)\).
It establishes both directions of the equality classification in every finite number of variables, including the dimension and reciprocity assertions.

I was an isolated agent with no role in developing the proof.
I read the claim and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), then checked the relevant argument of C2647 v1 and the cited comparison in Voutier.
A passage search also displayed assessment metadata for C2647, including a sentence about its support bound.
I verified the needed facts directly from the mathematics.
I saw no prior finding on C2649, review record, source audit or development discussion.

### Inputs and induction

In [C2647, Splitting a variable](../../claims/Yin_C_A2647_v1.md#splitting-a-variable), the centered circle logarithm has square-summable Fourier coefficients even at a tie, by radial convergence in \(L^2\).
The conditional mean lies between the log modulus of a nonzero face and a constant upper bound.
Induction thus gives integrability, with simultaneous zeros confined to null sets.
This justifies (3), additivity, nonnegativity and the successive face bound on every coefficient.

I checked the zero case of [the drop argument](../../claims/Yin_C_A2647_v1.md#a-uniform-drop-for-a-nonreciprocal-irreducible-factor).
For an irreducible of measure zero, (3) of C2649 forces both faces to have measure zero and equal modulus.
In particular the ratio in C2647 is constant with value one.
Coprimality and reflection in the Laurent ring then force reciprocity.
If there were more than two terms, a nonconstant irreducible face factor would have measure zero and hence be reciprocal by the same reasoning.
It would divide both faces.
The remaining primitive reciprocal binomials are exactly the removable factors up to units.
Widths add at the two extreme coefficients, so each such exponent difference has a coordinate of modulus one and different factors have disjoint active variables.
This verification needs no quantitative support bound.

The two signs of \(L\) occur with positive probability, and its mean is zero, giving \(0<\mu<\log 2\).
Thus in the positive range up to \(\mu\) the integer coefficients on the support are signs.
This excludes constants, one term, two terms and nonunit content.
In a proper factorization each nonunit has fewer active variables, and additivity allows exactly one positive factor, of measure \(\mu\).

### The irreducible case

For a face of positive measure the induction bound forces equality in the integrated maximum.
Continuity extends \(|B|\le |A|\) over the whole torus.
For a reciprocal irreducible divisor \(C+zD\) of \(A\), reflection gives \(|C|=|D|\), so \(z=-C/D\) lies on the circle and annihilates \(B\) for almost every choice of the other phases.
Clearing powers of \(C,D\) and comparing Fourier coefficients gives the identity over the fraction field, and primitivity gives divisibility in the Laurent ring.
This contradicts coprimality.
Thus \(A\) is a single nonreciprocal triangle up to the allowed operations.

Orthogonality allows at most three terms in \(B\).
A torus zero of \(A\) excludes a monomial.
For two terms, an odd exponent difference in some coordinate gives modulus two on half the sign cube, whereas \(A\) has modulus above one only on a quarter.
For three terms the equal second moments force \(AA^*=BB^*\).
Irreducibility and coprimality give \(B^*=AH\) with \(HH^*=1\), hence a signed monomial \(H\).
The shift of the reflected triangle must be one on each already active coordinate.
The other active coordinates, including the splitting variable, give exactly the nonempty block \(U\) after inversions and a sign choice.

Suppose both faces have measure zero and \(z\) is active only in \(A\).
The phase \(zV\) in its unique binomial remains Haar conditional on all the other coordinates.
A nonzero centered remainder takes both signs beyond some fixed distance from zero, so the absolute value inequality is strict on an interval around zero of positive \(L\)-probability.
If the remainder vanishes, equality of the remaining moduli makes the squares of the reciprocal products associates, forcing both products to be units by coprimality.
This leaves three terms.

For a shared variable, the conditional involution \(v\mapsto\bar w\bar v\) negates the logarithmic difference.
Convexity therefore permits dropping the shift before averaging, without assuming its independence from \(w\).
A nonconstant \(w\) is Haar and independent of \(v\), making \(v,wv\) independent and giving the same strict inequality.
The value \(w=1\) identically violates coprimality.
For \(w=-1\), the maximum increases strictly wherever \(|1+v|<1\), and never decreases.

### Converse and scope

Each varying coordinate of a binary triple singles out one vertex after a possible inversion.
Distinctness gives at least two nonempty disjoint blocks, so signs can be normalized and \(X,Y\) are independent Haar phases conditional on \(Z\).
The triangle has measure \(\mu\) and lacks central symmetry.
Its translated reflection in the second form has equal modulus and the same direction space.
The independent block \(U\) preserves the measure by (3), adds exactly one affine dimension and pairs the terms under reflection.
Full dimension therefore forces \(Z=1\) and a single variable in each required block.
All allowed transformations and removable factors preserve the measure.

I verified the comparison in [Voutier, arXiv:2612.35409v1, Corollary 1.6](../../literature/pdf/Vou26--arxiv-v1.pdf#page=3) against the definitions on pages 1–2.
Its smallest limit point is \(e^\mu\) in the multiplicative convention for univariate irreducible nonreciprocal polynomials.
The citation is accurate and serves only as context.
I did not audit its proof.

In the determinant application two columns taken from the same rank-one summand give zero by multilinearity and dependence.
The result applies when the resulting polynomial in independent scalar variables is nonzero and integral.
It gives no general lower bound after group substitution and does not settle either part of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2649 v1 statement](../../claims/Yin_C_A2649_v1.md#statement) | All finite dimensions, the gap, the necessary and sufficient forms, full dimension and reciprocity. |
| [Finding](#finding) | [C2649 v1 argument](../../claims/Yin_C_A2649_v1.md#argument) | Whole proof, both face cases, converse, direct inputs, source comparison and limits of the application. |
| [Finding](#finding) | [C2647 v1 argument](../../claims/Yin_C_A2647_v1.md#argument) | Width, integrability, circle means, coefficient bounds and the zero case only. |
