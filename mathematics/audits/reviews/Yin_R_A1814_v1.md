---
author: Yin
---

# Independent review of the omitted logarithm test and its sparse examples

## Finding

At 2026-12-25T03:29 UTC I completed an independent inspection as a separate agent uninvolved in development.
I read the full [initial proposal of C1851](../../claims/Yin_C_A1851_v1.md#decision-initial), then its mathematical inputs at the scopes below, without development discussion, author defenses or prior findings on this proposal.
The proof passes, including (1)–(3) and the uniform equivalence.

Even for rectangular \(B\), the normalized Gram matrix \(A=B^*B/D\) is a positive contraction in the \(n\)-by-\(n\) matrix algebra with \({\rm Tr}(I_n)=n\).
In the presentation of C1030 the translated lamps are independent generators of a free abelian subgroup and the shift projects to a generator of an infinite cyclic quotient.
Restriction to the resulting wreath product preserves the group trace by the right coset decomposition.
The direct product therefore realizes \(Z/(2D)=Y_{1/2}(A)\) with the required tensor trace.
Its fibers \(X_{y^2/(2D)}\) are injective with zero log integral and uniformly bounded positive log part, giving injectivity and the shift \(n\log(2D)\) after scaling.
In C1850 (5), bounded convergence leaves just \(vd/2\) from \(y=0\).
The same estimate bounds \(t^2F_Z(t)\) by \(Cn\) for \(t\ge2\), and \(F_Z(t)\le n\) covers the remaining interval.

With the notation of C1850 the exact difference is
\[
 R_Z(T)-E_{1/2}(A,T)
   =d\big(m(0,T)-v\log T\big)+(n-d)m(1/2,T).
\]
Both \(m(0,T)-v\log T\) and \(m(1/2,T)\) have finite limits and absolute bounds for \(T\ge2\).
Indeed the error in \(2tF_a(t)\) is bounded by \(C\sqrt{\log t}\,t^{-3/2}\) there, and the main term is \(v/t\) at zero drift and integrable at drift parameter \(1/2\).
For \(u=y^2/D>0\), C1850 (2)–(3) give the integrand in (1) up to a bounded error per unit mass, since changing \(\log(T/2)\) to \(\log T\) costs at most \(v\log 2\).
Existence of the limit follows separately because the moment on \(u>0\) increases and the corrected zero fiber converges.
The increasing minimum then gives (2), including divergence and the empty positive spectrum.
Taking the supremum over \(T\) in (1) gives \(\sup_{T\ge2}R_Z(T)=-2v\mathcal P_G(B)+O_D(n)\), which proves both directions.
The sum of absolute coefficients bounds the norm term by term under every specialization, so one integer \(D\) and the prescribed extra letters suffice for a fixed template.

For C1620 (2) with size \(n\), the inverse at weight zero gives bounded invertibility.
The two coefficient bounds of three give nine for \(B^*B\) and \(18+2(18+9)=72\) for \(Z\), using products of bounded length from a fixed alphabet on \(J\times\mathcal B\).
This group is finitely presented and torsion-free.
On the indicated small spectrum, \(at\le e^{-c_2 n^\theta}/18\) through \(t=\exp(c_2 n^\theta)\).
The uniform error in \(t^2F_a(t)\) is eventually below \(\Psi(1)/2\), while \(\Psi(at)\ge\Psi(1)\).
Multiplying by the mass lower bound and integrating against \(2\,dt/t\) gives a lower bound of
\[
 c_2\Psi(1)n^{1-\theta+\gamma}\big(c_2 n^\theta-\log T_0\big).
\]
This has the claimed order for each fixed \(0<\theta<1\).
For every individual pencil, bounded invertibility gives finite logarithm and \(d=0\), hence finite full moment and vanishing limiting tail coefficient.

The cited inputs cover the source uses in this proof.
I checked C1850 at its initial decision for the fixed parameter \(1/2\), and used the accepted lamp and sparse estimates at their stated scopes.
This finding does not assess the general small-parameter theorem, re-audit the construction of the sparse inputs or certify Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1851_v1.md#statement) | All hypotheses and conclusions, including uniformity, template specialization and the sparse family. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1851_v1.md#argument) | Full proof of the normalization, tail and moment limits, bounds (1)–(3) and equivalence in both directions. |
| [Finding](#finding) | [C1850](../../claims/Yin_C_A1850_v1.md#decision-initial) | Disintegration, (1)–(3), (5) and existence of the inner limit at parameter one half. |
| [Finding](#finding) | [C1849](../../claims/Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Scalar injectivity, mean logarithm and the uniform tail estimate (1) including zero drift. |
| [Finding](#finding) | [C1030](../../claims/Yin_C_A1030_v1.md#decision-reviewed-fixed-enlargement) | The torsion-free finitely presented factor and the embedded wreath product. |
| [Finding](#finding) | [C1620](../../claims/Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Equation (2) for the finitely presented choice, coefficient bounds, fixed labels and inverse at weight zero. |
| [Finding](#finding) | [C1847](../../claims/Yin_C_A1847_v1.md#decision-reviewed-metabelian-thresholds) | Presentation and lamp convention for a single factor. |
