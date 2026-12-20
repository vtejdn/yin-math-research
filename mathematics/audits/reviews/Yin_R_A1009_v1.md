---
author: Yin
---

# Recovery of all matrix ranks from ideal powers on a regular curve

## Finding

At 2026-12-20T22:37 UTC I independently reviewed the entire [statement](../../claims/Yin_C_A1050_v1.md#statement) and [argument](../../claims/Yin_C_A1050_v1.md#argument) of C1050 v1 as registered in the [initial decision](../../claims/Yin_C_A1050_v1.md#decision-initial) of 20 December 2026.
I was the isolated reviewing agent for Yin and took no part in proof development.
For this initial review I received the fixed claim, the applicable rules and human requirements, the named inputs with their necessary dependencies and the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I saw no proposer discussion, defense or earlier finding on this claim.
I found the full argument valid under the stated hypotheses.
This checks the algebraic rank comparison on the curve and leaves the broader Task outside the verdict.

### Local and primary ranks

The [DVR criterion](../literature/The26b/Yin_U001.md#local-valuation-interface) applies at every maximal ideal since the dimension is one and the domain is normal and Noetherian.
For \(T=A_{\mathfrak p}\) and \(L=\kappa(\mathfrak p)\), the [regular parameters in C1038](../../claims/Yin_C_A1038_v1.md#regular-parameters) use [formal smoothness, the graded pieces and Krull intersection](../literature/The26b/readme.md#yin-on-regular-parameters).
The stated separability, including transcendental extensions, suffices to lift the residue field compatibly over \(K\) through the square-zero steps.
Taking a uniformizer \(u\) of \(T\) gives the scalar identifications through every order and the embedding into \(L[[u]]\).
No separability of the fraction field is required.

In [C1036](../../claims/Yin_C_A1036_v1.md#atoms-and-components-of-the-rank), the [central projections of C1034](../../claims/Yin_C_A1034_v1.md#splitting-at-one-central-function) preserve equality of restrictions, since \(a^i X\) is scalar for scalar \(X\).
The cylinder limits therefore recover the same weights and the same scalar values after normalization at each positive atom, even for an uncountable spectrum.
[Full central denominators](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization) preserve those values in the localization.
At zero this already determines the entire rank by [C1023](../../claims/Yin_C_A1023_v1.md#statement).

For a normalized primary rank \(\sigma\) localized at a maximal ideal, take a scalar lift \(D\) over \(T\) with \(b\) columns of any matrix over \(T/(u^n)\).
By [C982, (2)](../../claims/Yin_C_A0982_v1.md#dimensions-of-projected-equations), the [annihilator value in C1036, (3)](../../claims/Yin_C_A1036_v1.md#rank-on-one-annihilator) is
\[
  \sigma\!\begin{pmatrix}u^n I_b\\ D\end{pmatrix}
       -\sigma(u^n I_b).
\]
In particular the mass is \(1-\sigma(u^n)\).
Here the choice \(u\in T\) in C1038 suffices, so no action of the completion on arbitrary modules is presumed.
At zero mass every matrix value vanishes by the size bound.
At positive mass the normalized rank pulled back to \((E\otimes_K L)[u]\) is known on all of \(L[u]\).

The first paragraph of [C1049](../../claims/Yin_C_A1049_v1.md#uniqueness-at-a-nilpotent-block) gives precisely the required unrestricted uniqueness.
The common restriction on \(E\otimes_K L\) from C1023 permits [the coproduct extension of C982](../../claims/Yin_C_A0982_v1.md#the-extension).
In its faithful quotient the commutant of the variable pulls back to a closed, inverse-closed subring containing \(E\otimes_K L\) in \(B_L(E)\).
Generation and the center assertion in C1023 give commutation with all of \(B_L(E)\) and allow [C1020](../../claims/Yin_C_A1020_v1.md#central-restriction) with center \(L\).
This needs neither regularity of the algebraic tensor product nor the maximal value of the nilpotent rank.
Surjectivity of the quotient map gives uniqueness at level \(n\), and the error bound \(b(1-e_n)\to0\) in [C1036](../../claims/Yin_C_A1036_v1.md#statement) gives injectivity on the original ranks.

### Scalar classification and source coverage

I checked [JL20, arXiv v1](../literature/JL20/readme.md#dedekind-domains), pp. 3–5 and 12–16, including Proposition 1.3, the labels on p. 13, Theorem 3.5 and the remark on p. 16.
The hypotheses give a Dedekind domain distinct from a field.
The module and matrix rank correspondence preserves convex combinations by its finite presentation formula.
The lower left block \(C\) on p. 5 has size \(k\times m\) by the displayed maps, reversing the printed size.
On p. 16 the displayed bound is correctly non-strict, with equality possible at a single finite label.
Neither slip affects the classification.
I accept the external results at their stated uses, relying on the recorded Stacks Project inspections and checking the local interfaces above.
I found no missing source input and did not re-audit the complete external proofs.

Since all denominators outside \(\mathfrak p\) are units modulo \(\mathfrak p^n\), the global and local quotients agree.
The rank of the expanded matrix divided by \(n\) is normalized, and scalar elimination computes image length divided by \(n\) because each simple factor has \(L\)-dimension one.
This gives the indicated scalar label for every choice of coefficient field and completion uniformizer.
Injectivity thus makes those choices immaterial.
Countable mixtures lift coordinatewise by the matrix size bound.
The closed rank axioms give compact Hausdorff spaces, so the continuous affine bijection transfers the topology, extreme points and uniqueness of mixtures.

Any finite generating row for \(\mathfrak p^j\) factors through every other such row.
It has a unit entry at each other local point since containment in that prime would force containment of \(\mathfrak p\), and it has a nonzero entry generically.
At order \(n\) over \(\mathfrak p\) its image has length \(\max(n-j,0)\), directly for the row without any transpose convention.
Hence \(b_{\mathfrak p,j}-b_{\mathfrak p,j-1}=\sum_{n\ge j}w_{\mathfrak p,n}/n\), yielding (1) also at \(j=1\).
This covers nonprincipal powers of every order.

### Matrix expansion and order

For each fixed \(X\) the finitely many \(E\)-coefficients span all series coefficients over \(L\).
The [terminal calculation in C1046](../../claims/Yin_C_A1046_v1.md#the-terminal-output) applies to \(E\otimes_K L\) with its C1023 rank.
The truncated ranks before division are exactly \(a_{\mathfrak p,n}\).
Their increasing increments converge to the rank on the tensor subring identified with \(E\otimes_K L((u))\), hence to \(r_0(X)\) by C1023 twice, including restriction along \(\operatorname{Frac}(A)\hookrightarrow L((u))\).
The first increment is the residue rank.
Thus the nonnegative successive differences sum at each prime to the residue loss.
In the first \(n\) tails the term \(h_{\mathfrak p,j}\) occurs \(\min(j,n)\) times.
Averaging and summing nonnegative terms against the countable mixture gives (2) with the stated sign.

By [C1035](../../claims/Yin_C_A1035_v1.md#sublevels-over-the-ground-field) the residue loss at least \(\epsilon>0\) occurs on a closed set missing the generic point in \(\operatorname{Spec}A\).
Noetherianity allows choosing a maximal member among ideals containing the chosen nonzero function and lying in infinitely many primes, if any exist.
Such a member cannot be prime in dimension one, so the two larger ideals in the argument give the required contradiction.
This yields finite exceptional sets and countable support on taking \(\epsilon=1/l\).
Off the exceptional set the sum is bounded by \(\epsilon\sum_{\mathfrak p,n}w_{\mathfrak p,n}\le\epsilon\).
On it, the sums of the remaining \(h\)-tails can be made less than \(\epsilon\) in total, independently of \(\rho\).
Nonnegativity keeps the resulting \(2\epsilon\) bound for every larger finite subset.
Increasing all generating row ranks decreases the losses in (2), hence increases every matrix value, and the converse follows by testing those rows.
For scalar matrices the local diagonal reduction gives a single jump of size one at each strictly positive finite valuation, with zero and unit entries contributing none.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1050_v1.md#statement) | All hypotheses, affine homeomorphism, extreme ranks and weights, all ideal powers, nonnegative coefficients, uniform convergence, comparison on all matrices and scalar elementary divisors. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1050_v1.md#argument) | Whole argument and named inputs at use, including local coordinates and annihilators, polynomial rank uniqueness, the Dedekind classification, Laurent increments and finite exceptional sets. |
