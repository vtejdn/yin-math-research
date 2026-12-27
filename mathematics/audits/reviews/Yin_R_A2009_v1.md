---
author: Yin
---

# Independent review of the finite coset test and the growth of powers

## Finding

At 2026-12-27T06:58 UTC I independently reviewed for Yin the entire statement and argument of [C2042 v1](../../claims/Yin_C_A2042_v1.md#decision-initial), fixed by its initial decision of 2026-12-27T06:55 UTC.
I worked in a separate agent context and took no part in developing the proof.
I formed my mathematical judgment from the fixed text, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the pertinent mathematical inputs before checking the selected dependency decisions and their review coverage.
I received no prior verdict on C2042, development discussion or defense.

The proof establishes all three conclusions with the stated hypotheses.
In particular the height-dependent logarithmic bound concerns injective **integral** inputs under (1), and arbitrary integral inputs under the corresponding test on the Gram matrix.
The constants for an individual complex input in (2) may depend on its actual coefficients, as is already necessary for a small nonzero scalar.
Neither the existence of the cover in general nor completion of A0006 follows.

### Elimination and reconstruction

Every surviving label of the selected sum on \(Hx\) must occur on the opposite side, coefficient by coefficient through the truncation.
For \(z\in Hx\cap Ky\), multiplication on the right by \(z^{-1}\) carries the intersection onto \(H\cap K\), proper in \(H\) by maximality and the grouping of equal subgroups.
Assigning a label once among its possible intersections therefore gives the stated new variables, with \(zx^{-1}\in H\) in the split equation.
The selected rows of \(M\) span its row space over \(F(t)\), and restriction to \(J\) is injective on that space.
Thus \(M_{*,J}\operatorname{adj}(M_{I,J})M_{I,*}=\Delta M\) holds polynomially, so (5) loses no truncation order.
The rank-zero test is precisely \(v=0\).

Initially the entries of \(s_i(I-tX)\) have at most \(s+1\) terms.
Per step at most \(D\cdot D^2\cdot 2D^2\) pairs need variables, and the final label split has at most \(D(D^2+D)\) coordinates.
An adjugate entry times a matrix entry uses at most \((D-1)!D^D\) terms, with at most \(D\) selected rows in the product.
Including the determinant term and at most \(D\) choices and \(D\) terms from the prescribed right side gives the stated residual bound and degree at most \(D(D+1)\).
All counts fit the next \(D_a\), and at most \(2^m-1\) nonempty index intersections and one trivial group can be eliminated, each only once.
Thus vanishing through \(N\) forces polynomial vanishing, also if the unknowns disappear early.

Each lifting step divides only in \((\operatorname{Frac}\mathbb CH)(t)\), since each entry of \(v\) uses subgroups of the eliminated group \(H\).
Nonzero denominators act injectively by Fourier transformation on their finitely generated support subgroup and decomposition into right cosets.
Hence inclusions into \(U((t))\) agree, and (5) suffices for the displayed solution by the minor, with zero free entries.
Adding the restored right translates uses only those field identities.
The bounded number of sums, products and divisions permits clearing fractions without cancellation, with bounded degrees and term counts and polynomial growth of the integral coefficient sums.

For the function interpretation, each finite relation can be read in one ordered finitely generated abelian parent, regardless of orderability of \(G\).
In [C1419's partition](../../claims/Yin_C_A1419_v1.md#passing-from-a-formal-relation-to-a-finite-identity) the retractions reassemble each original fraction and give zero sum on each piece through \(q\).
The retracted coefficients lie in the field of the restricted intersection, hence in \(F_L\) for the original intersection \(L\).
For \(yq\) on this piece every containing coset gives zero under the prescription if \(q\notin L\), by the induction inside any containing subgroup that contains \(q\).
Otherwise all give \(\ell_L(yq)\).
This proves consistency, including for non-finitely generated original groups.
Right translation and inclusion now preserve the coefficient functions.
From the lowest degree the equation for \(V\) forces zero negative coefficients, then \(v_0\) and its successive right products.
The finitely many labels of each lifted numerator and denominator generate a subgroup supporting every coefficient by inclusion compatibility, keeping the same representative.

### Inverses and the trace estimate

After substitution, coefficient comparison gives \(R_{-1}=I+R_{m-1}Y^m\) for every \(m\ge1\) and \(R_{-1}Y^h=0\).
Thus \(Y\) is injective on \(\operatorname{im}Y^h\), hence bijective there by equality of the finite traces of the nested image projections.
On this image \(-R_{h-1}Y^h\) acts as the identity for \(h>0\) and \(-R_hY^h\) inverts \(Y\), while both vanish on \(\ker Y^h\).
For \(h=0\) the projection is \(I\) and the inverse is \(-R_0\).
Right multiplication by a group polynomial preserves the stated space of fractions.

At zero, bounded orders in series division and bounded \(h\) preserve the polynomial height bound \(A=C(2+\|X\|_{\ell^1})^B\) for the relevant integral fractions.
The [C2037 cutoff](../../claims/Yin_C_A2037_v1.md#uniform-bounds-on-the-abelian-fractions) uses a coefficient of modulus at least one in each nonzero denominator.
Its overlap induction gives exponent \(1/(2^l-1)\) for at most \(l\) terms, independently of their exponents.
Cutting at \(u=2At\le1\) leaves norm at most \(1/(2t)\) after enlarging \(C\), so the inverse singular space at or above \(1/t\) has trace at most the discarded rank \(C'u^\alpha\).
Taking the trivial bound \(k\) as well, the negative part of the logarithm is at most \(k/\alpha+k\log(1/t_0)\), where \(C'(2At_0)^\alpha=k\) and \(C'\ge k\).
This uses the summed trace and gives the required logarithmic dependence.
For bounded integral height the actual label count is bounded by that height.
For \(X^*X\) the normal inverse on the positive spectrum gives the same calculation with at most \(s^2\) labels and squared height, and the omitted-zero logarithm doubles, including for the zero matrix.

### The recurrence and passage to lower rank

After a finite shift the nonzero endpoints of the recurrence make the transition on consecutive states invertible, with a polynomial series giving a zero tail.
Evaluation modulo the cyclic minimal polynomial at any root \(\beta\) works also for multiple roots.
Clearing the fixed linear functional in a field basis multiplies the monomial count by at most a constant.
The Euler derivation separates all exponents, and a constant in the finite extension has constant minimal-polynomial coefficients by differentiation and minimality.
Thus division by \(a\beta^n\) identifies the solutions of (6) over \(F\) with \(\mathbb C\).
A coordinate gap wider than the full set of shifts in (6) would give two disjoint nonzero solutions.
Consequently all widths at the selected indices are \(o(n)\).

After removal of the coordinate minima the determinant of multiplication has degree \(o(n)\) in numerator and denominator because the basis multiplication table is fixed.
Taking irreducible orders in the norm identity excludes every noncoordinate factor and gives \(d m_n-n\ell=o(n)\).
If \(\gamma=\beta^d z^{-\ell}\) were nonconstant, a transcendence basis containing it would give a finite extension over the resulting rational field.
One common denominator raised to the maximal product length clears every matrix term representing \(\gamma^n\) in that field basis.
The length is \(o(n)\) even counting inverse variables, so a diagonal numerator would have degree \(o(n)\) while divisible by the \(n\)-th power of a basis variable.
This proves the monomial assertion, immediate also in rank zero.

The primary expansion after a common power permits one fixed Laurent denominator on each residue.
Every selected window of fixed length still has \(o(m)\) labels per state, since only finitely many forward shifts are involved.
Connected input components for multiplication by the denominator have output diameter \(o(m)\) by the fixed edge bound, whereas distinct monomial directions separate by at least \(m-O(1)\).
Disjoint component outputs therefore give divisibility separately in every direction.
Modulo the divisible vectors one full window of zeros propagates by the scalar recurrence.
Division on the finite-dimensional span of the tail then has fixed finite support.

The finite-index enlargement leaves distinct covering groups incomparable up to finite index, so each actual overlap lies in a coset of strictly smaller rank.
For the expansion \(u\) of \(f=a/b\), suppose \(b^{l+1}Du=b^{l+1}Df\) for a product \(D\) of \(l\) derivations.
After differentiation by \(\partial_\chi\) and multiplication by \(b\), the two terms containing \((l+1)b^{l+1}\partial_\chi b\) agree by this same identity.
This proves the next equality with \(b^{l+2}\partial_\chi D\), starting from \(bu=a\).
Thus clearing a common power for \(P\) gives \(Pu=Pf\) because \(Pu\) already has finite support.
This avoids differentiating any chosen retraction.
The rational recurrence applies since right multiplication by \(X^c\) increases support size by at most a fixed factor for each \(c\).

On the chosen common residue, directions with a positive power in a lower-rank group split into finitely many cosets of that group.
For every other direction two visits to any one such coset with the same right factor would put a positive power in the subgroup.
This also applies after adjoining any one-step right factors to either side and replacing \(g^{m+1}\) by \(g^m g\).
Thus even the two product supports outside the next cover are eventually disjoint, excluding cancellation between them.
The lower-rank restriction evolves by \(X^p\) on a tail and retains the sublinear subsequence.
Induction from rank zero, adding the finitely many moving labels and taking fixed forward shifts prove boundedness at all times.
For injective integral \(X\) this supplies exactly the hypothesis of C2035 (4).
The cyclic binomial example has \(n+1\) labels, and the two free factors give disjoint degree-\(n\) supports for \(n>0\).
In the latter example the first diagonal entry alone forces degree at most \(b-1\) for a nonzero polynomial with at most \(b\) labels, whereas C2037 (6) requires more than \(b\) independent polynomials.

### Source scope

I found no missing substantive source for these uses.
I checked the extension of an independent singleton in the [first paragraph of the proof of Lemma 9.26.3](../../literature/pdf/The26b/030D--20261220.html#030F) with a finite generating set enlarged by \(\gamma\).
The remaining generators are algebraic, hence yield a finite extension.
I checked the selected decisions and the applicable coverage in [R2004](Yin_R_A2004_v1.md#finding), [R1375](Yin_R_A1375_v1.md#finding), [R2000](Yin_R_A2000_v1.md#finding) and [R2002](Yin_R_A2002_v1.md#finding).
This review uses the established inputs at those scopes without a new full audit of their underlying sources.
[C143](../../claims/Yin_C_A0143_v1.md#statement) serves only as a comparison with formal resolvents.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2042 v1 initial decision](../../claims/Yin_C_A2042_v1.md#decision-initial) | Fixed selection of the statement, argument, dependencies and comparison. |
| [Finding](#finding) | [C2042 v1 statement](../../claims/Yin_C_A2042_v1.md#statement) | All hypotheses and conclusions (1)–(3), including finite generation, all spectral parameters, integrality and the Gram case. |
| [Finding](#finding) | [C2042 v1 argument](../../claims/Yin_C_A2042_v1.md#argument) | Whole proof, including counts, both lifts, quantitative estimates, recurrence, induction and examples. |
| [Finding](#finding) | [C2037 v1](../../claims/Yin_C_A2037_v1.md#decision-reviewed-finite-polynomial-test) | Abelian field embeddings, image stabilization, inverse and cutoff arguments, and the threshold in (6) for the comparison. |
| [Finding](#finding) | [C1419 v1](../../claims/Yin_C_A1419_v1.md#decision-reviewed-coset-expansions) | Ordered splitting and reassembly of finite relations inside a finitely generated abelian parent. |
| [Finding](#finding) | [C2033 v1](../../claims/Yin_C_A2033_v1.md#decision-reviewed-spacing-and-cosets) | Extension and constants of the Euler derivation for (6). |
| [Finding](#finding) | [C2035 v1](../../claims/Yin_C_A2035_v1.md#decision-reviewed-support-dichotomy) | Component separation adapted to sublinear windows and conclusion (4) for injective integral matrices over torsion-free groups. |
| [Finding](#finding) | [The26b Section 9.26](../literature/The26b/readme.md#yin-on-transcendence-degree) | Extending the singleton containing the presumed transcendental element to a basis. |
| [Finding](#finding) | [C143 v1](../../claims/Yin_C_A0143_v1.md#statement) | Comparison only. The proof uses the directly constructed formal left inverse. |
