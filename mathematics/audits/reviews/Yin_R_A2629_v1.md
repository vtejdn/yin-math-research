---
author: Yin
---

# Independent review of the multiaffine support bound in C2647 v1

## Finding

At 2026-12-31T01:28 UTC I found the full [statement](../../claims/Yin_C_A2647_v1.md#statement) supported by the [argument](../../claims/Yin_C_A2647_v1.md#argument), including the proposed recursion and finiteness of the set of logarithmic measures.
I performed this initial review as a separate agent outside proof development, with the fixed mathematical text, the original Task contract, the relevant C1799 comparison and the specified primary-source pages.
I received no proof-development discussion, author defenses or prior findings and relied on no earlier review.

### Splitting and the uniform decrease

Extreme coefficients multiply in the domain of Laurent polynomials in the other variables.
Thus each active coordinate belongs to just one nonconstant factor, and every binomial to be removed has a pivot exponent of absolute value one.
Solving at this pivot identifies its quotient ring with a Laurent domain, and the corresponding character is uniform on the circle.
This justifies both irreducibility and removal at zero logarithmic cost, even for signed mixed exponents.

For a linear split the centered logarithm has Fourier amplitudes bounded by \(1/j\) in the real-part expansion.
Square summability gives the boundary limit in \(L^2\), with the pointwise limit identifying it off the single possible root.
Factoring a general one-variable slice gives the claimed norm bound by the triangle inequality.
The conditional mean has bounded positive part and its negative part is controlled by that of the log modulus of the leading coefficient.
Induction therefore justifies square integrability and the successive integrations, since the nonzero leading coefficient vanishes on a null set by the same variable induction.
Following leading coefficients gives nonnegativity for integral inputs, including those of unrestricted width used later.
For multiaffine inputs the conditional maximum controls either face, giving (2) and the coefficient bound.

At any fixed active split of a primitive irreducible, both faces are nonzero and coprime over the rational Laurent ring.
First assume the irreducible is nonreciprocal.
For a second active variable, rank one would give two genuine linear factors over the remaining fraction field, each with both degrees present by activity.
Gauss's lemma excludes this, so \(P\ne0\).
For the difference of the ratios in (1), the four choices of denominators \(ac,a\bar d,\bar b c,\bar b\bar d\) give numerators \(P,Q,-\bar Q,-\bar P\), respectively.
The selected denominator has modulus \(UV\) almost everywhere, including ties with either permissible choice.
When \(Q\ne0\), subtracting \(\log\max(|P|,|Q|)\) from the sum of the two log moduli and then subtracting \(\log(UV)\) costs at most \(\log 2+4B\) in mean.
The first Fourier coefficient contributes a factor \(1/2\), and (2) gives a decrease of at least \(e^{-4B}/8\ge\delta\) to the smaller face.

When every \(Q\) vanishes, proportionality to \((\bar d,\bar c)\) on almost every slice makes the integrable log ratio invariant under each coordinate average.
Their product is the full average, also covering a single active variable.
The identity of squared moduli gives a rational proportionality constant by the constant terms.
Coprimality gives \(A\mid\bar B_1\) and, by reflection of \(B_1\mid\bar A\), the reverse divisibility.
The rational unit times a monomial would give reciprocity if its scalar had modulus one.
Otherwise the two matched integer coefficient moduli differ by at least one and are at most \(e^B\), giving a decrease of at least \(e^{-B}/2\) by (2).
This proves the required existence of a smaller face separately in **every** active coordinate.

A reciprocal irreducible with more than two terms has reflected faces with equal modulus and at least two terms each.
A reciprocal nonconstant factor of either would divide both.
Consequently there is a nonreciprocal face factor, which has measure at least \(\delta\) by (3) and nonnegativity.
Primitive reciprocal binomials are exactly of the removable type up to units.
Additivity now bounds the retained nonconstant factor count by \(R\), including multiplicities.

### Face factors and disjoint term sets

The unit binomial factors of one face use disjoint sets of active variables, giving a simultaneous signed monomial coordinate change with diagonal pivot entries \(\pm1\) and all unchosen coordinates fixed.
The inverse expresses each old pivot using only its own new pivot and unchosen coordinates.
Thus the other face still has width at most one in each pivot, even if some unchosen widths increase.
The specialization \(c-d\) is nonzero by coprimality, also when the pivot is inactive in that face.
The estimate \(2(1-\operatorname{Re}\rho)\ge |1-\rho|^2\) followed by the geometric mean gives a contribution at least \(\exp(2m(c-d)-2m(B_1))/4\) for each pivot.

Centering in the chosen coordinates preserves the correlation with \(Y\) and costs at most twice the \(L^1\) norm of \(X\), hence at most \(4B\).
The successive averaging differences are orthogonal, each of norm at most two by the two linear log estimates and contraction.
Thus \(\|Z\|_2\le2\sqrt{k}\).
The fourth moment of \(Y\) has only the single-index and paired contributions \(3k/8+3k(k-1)/4\).
Interpolation and Hölder give \(k^{1/4}\le4e^{2B}\sqrt{8B}\), hence \(k\le2^{14}B^2e^{8B}\le K\).
Exchanging faces gives the same bound on the other side.

For three terms the two cases in (5) give gains at least \(\log(4/3)/3\) and \(\log(5/4)/3\) over the average log coefficient modulus.
In the second case the two shorter terms project onto their bisector with sum at least \(3\sqrt3 M/4\) on an event of probability \(1/3\).
Fresh independent rotations of the three blocks preserve the joint law, so each level adds \(1/24\) to the lower bound starting with one term.
Nonzero integral Laurent polynomial coefficients in the remaining variables are nonzero almost surely and have nonnegative mean logarithms.
A common rotation permits the extra constant by the same circle maximum formula.
Thus \(L\) terms force \(m\ge B+1\).

### Recursion and scope

At zero budget the factor gap leaves one term, including the case of no active variables.
At step \(j\) each chosen smaller face of a nonreciprocal irreducible has at most \(2^K H(j-1)\) terms before removal.
Inverting individual variables to orient these faces preserves all the chosen subsets of the term list.
Among distinct size-\(t\) columns with \(t\ge1\), a maximal disjoint family either gives a sunflower of size \(L+1\) immediately or has union of size at most \(Lt\) meeting every set.
In the latter case, above \(t!L^t\) columns some element occurs more than \((t-1)!L^{t-1}\) times, and its deletion in that subfamily preserves distinctness.
This proves the stated sunflower bound by induction from the single possible empty set.
Deleting one sunflower column's terms leaves a nonempty petal for every other column by distinctness and equal size.
No surviving terms coalesce, since they all had exponent zero in the deleted coordinate.
They yield the forbidden \(L\)-term linear sum with nonzero polynomial coefficients and possibly a constant, in a face of measure at most \(B\).

Keeping one copy of each incidence column preserves distinct rows, giving \(U_j\).
The reciprocal case uses this already established nonreciprocal estimate at the **same** \(j\) on at most \(R\) face factors, giving \(2U_j^R\) terms in all.
Taking products of at most \(R\) retained factors gives \(H(j)\), with integer content affecting only coefficients.
All recursion indices are finite integers and \(R\delta=B\).
Differences from a single supported point give the dimension bound.
After monomial normalization, grouping equal columns uses products of disjoint independent Haar coordinates, so the measure is unchanged and at most \(2^{N(B)}\) coordinates suffice.
The coefficient bound applies to the reduced polynomial itself, leaving finitely many integer arrays and hence finitely many measures.

This applies to a nonzero integral determinant polynomial whenever it meets the width and measure hypotheses.
It supplies no general bound for larger widths or for the omitted-zero group-ring determinants in the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
This is a Claim review only.

### Source verification

I found the substantive attributions adequate for the proof, with one typographical caveat in a comparison source.
[Erdős and Rado](../../literature/pdf/ER60.pdf#page=1), pp. 85–86 and [89–90](../../literature/pdf/ER60.pdf#page=5), distinguish general systems from the distinct-set function in the proof of Theorem III.
The latter gives the applicable recurrence with \(a=L,b=t\), and the local induction independently supplies the weaker bound used here.
[BBLM05, arXiv v1](../../literature/pdf/BBLM05--arxiv-v1.pdf#page=3), pp. 3–4, Proposition 1, uses independent coordinate replacement with factor \(1/2\).
Conditional on unchosen coordinates, replacing one pivot doubles the mean squared distance to its coordinate average, exactly as required.
The direct orthogonality argument also proves the estimate.

[RTW25, arXiv v2](../../literature/pdf/RTW25--arxiv-v2.pdf#page=2), pp. 2–4, discusses the stronger Steinhaus comparison, with the zero-index value understood through the stated limit as \(p\downarrow0\).
The display on p. 2 prints \(\mathbb E\exp(\log|S|)\), which equals the arithmetic mean of \(|S|\).
The limit gives \(\exp(\mathbb E\log|S|)\), as follows by differentiating \(\mathbb E|S|^p\) at zero from the right using boundedness and log integrability.
The local proof of (5) uses neither that display nor the sharp constants.
The [C1799 v1 statement](../../claims/Yin_C_A1799_v1.md#statement) concerns monomial substitution for a given term count and supplies no premise here.
I checked these source uses without auditing the external proofs, the background search history or any priority question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2647 v1 statement](../../claims/Yin_C_A2647_v1.md#statement) | All finite dimensions, integer budgets, width and removal hypotheses, recursive support bound, coefficient and dimension bounds, and finiteness of measures. |
| [Finding](#finding) | [C2647 v1 argument](../../claims/Yin_C_A2647_v1.md#argument) | Whole proof, including (1)–(5), both irreducibility cases, face factors, incidence counting, induction, consequences and direct source uses. |
