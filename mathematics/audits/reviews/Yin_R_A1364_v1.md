---
author: Yin
---
# Sharp assembly trace denominators from one vertex

## Finding

On 2026-12-23T12:13 UTC I independently checked the full [C1408 proposal](../../claims/Yin_C_A1408_v1.md#decision-initial) for Yin.
I took no part in its development and received the fixed proposal, its required mathematical inputs and the applicable rules in isolation, without development dialogue, defenses or prior verdicts.
The argument passes with C1406 and C1407 taken as stated inputs subject to their separate adoption.
I checked their use here and did not review their proofs or Task completion.

For \(m>0\) the scalar action on the join is free, and small closed stars disjoint from their nonidentity translates give unique lifts of the vertices of a simplex once one lift is fixed.
Subdivision of the quotient gives a finite flag link of dimension \(2m-1\).
C1407 therefore gives a finite proper model of dimension \(2m\) with the prescribed isotropy and a finitely presented group.
A finite subgroup of \(G^j\) embeds in the product of its projections, so its order divides \(d^j\), attained by \(F^j\).
This checks the exact rank denominators on all powers.

The coordinate retractions preserve every previously adjoined face.
The resulting surjections onto the intersections in both degrees give joint injectivity of the face restrictions by Mayer–Vietoris.
Thus the cancellation on each face proves the integral splitting on the union.
After free descent, the degree-one splitting gives the relative injection and the degree-zero splitting lifts torsion to torsion.
On the free subcomplex uniqueness of the normalized idempotent gives \(e_X=1\) rationally.
Consequently the integral class supplied by C1406 for \(a(e_X-1)\) can indeed be made relative.

The punctured closed cone is \(L\times(0,1]\) in the maximum coordinate radius.
Its full inverse image is a covering, so radial transport extends the induced link covering up to the attaching boundary.
Filling the centers uses exactly the vertex links of C1407.
The resulting pushout along the boundary gives excision for the induced disk pair.
The triangulated sphere and its cone are finite \(F\)-CW complexes.

I checked the cited Lück–Oliver results in the authors' copy and accept their applicability without a full review of their proofs.
[Theorem 3.2 and Lemmas 3.4–3.5](../../literature/pdf/LO01.pdf#page=14) apply to the finite proper pairs and free quotient here.
[Definition 3.13 and Theorem 3.14](../../literature/pdf/LO01.pdf#page=23) give a generator over \(R(F)\).
The choice in C1408 uses even minus odd exterior powers at the origin.
The [chain complex convention on page 22](../../literature/pdf/LO01.pdf#page=22) writes odd minus even, so one chooses the sign of the generator accordingly.
This normalization gives \(z=(1-\lambda)^m\), and the absolute image of \(u\) acts by \(z\) on the relative group.

The relative injection carries \(ru\) rationally to \(a(e_X-1)\), whose square is \(-a\) times itself.
Hence \(r^2z=-ar\) integrally by additive torsion-freeness.
For \(m>0\) the dimension of \(z\) vanishes, forcing \(r\) into the augmentation ideal.
Together with \(rz=a(\rho/d-1)\) this gives the extra power in (2), and the coefficient of a nontrivial character gives \(d\mid a\) for \(d>1\).

The defining relation is \(t\rho=0\), so lifting (2) to polynomials and dividing by \(\rho\) over the rationals indeed gives integrality through degree \(m\).
For \(p\mid d\) the bound \(-j/(p-1)\) on the valuation of the coefficient of degree \(j>0\) in \(f-1\) is strict except at \(j=p-1\), where the binomial numerator is a unit.
In \(f^{-1}\) only the product of \(k\) copies of that term reaches valuation \(-k\) in degree \(k(p-1)\).
This forces each claimed exponent, with zero floors covered by \(d\mid a\).
C1406 gives the matching upper bound in both dimension ranges.
The trace subgroup contains \(1\), so its least denominator determines it.
For \(m=0\) the normalized regular idempotent on a point has denominator \(d\), and normalized dimensions on the finite powers attain \(1/d^j\) on the trivial summand.
The formulas also give denominator one for \(d=1\) and the stated \(2^{m+1}\) versus two for \(d=2\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1408_v1.md#statement) | All orders, dimensions, trace image, finite-support ranks on every power and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1408_v1.md#argument) | Full construction, integral splitting, disk identification, relative equation and prime valuations. |
| [Finding](#finding) | [C1406](../../claims/Yin_C_A1406_v1.md#statement) | Application of (1) and (2) to this finite proper model. |
| [Finding](#finding) | [C1403](../../claims/Yin_C_A1403_v1.md#statement) | Trace normalization and uniqueness of the idempotent used in C1406. |
| [Finding](#finding) | [C1407](../../claims/Yin_C_A1407_v1.md#statement) | Flag link, prescribed covering, model, finite presentation and product rank theorem. |
| [Finding](#finding) | [Lück–Oliver, pp. 14–15](../../literature/pdf/LO01.pdf#page=14) | Multiplicative exactness, excision, induction and free descent. |
| [Finding](#finding) | [Lück–Oliver, pp. 22–23](../../literature/pdf/LO01.pdf#page=23) | Representation disk, Thom generator and sign at the origin. |
