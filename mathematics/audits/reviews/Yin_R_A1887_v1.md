---
author: Yin
---

# Periodic automorphisms, logarithmic tails and modular factorizations

## Finding

At 2026-12-26T07:59 UTC I independently reviewed for Yin the full [statement](../../claims/Yin_C_A1922_v1.md#statement) and [argument](../../claims/Yin_C_A1922_v1.md#argument) of [C1922 v1 as proposed at 2026-12-26T07:54 UTC](../../claims/Yin_C_A1922_v1.md#decision-initial).
I worked in a separate agent context with no role in developing or repairing the proof.
I formed my findings from the fixed mathematics, the relevant Task contracts and the necessary sources before checking the selected dependency decisions and the scope of their reviews.
I received no development discussion, author defenses or prior verdict on this claim.

**The argument establishes the full statement.**
The conclusion about [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) is conditional on a characteristic-zero factorization or a sufficient test for one.
The example with all modular factorizations has zero regular kernel for the target matrix, so it leaves the torsion-free questions open.

### The two tails

Injectivity gives a unitary polar factor by finiteness.
In (2), multiplication on the left by \(\alpha(A)^{-1}\) and on the right by \(B^{-1}\) gives the two expressions for \(X\).
The three translates of \(X/2=\beta(B)B^{-1}\) cancel in descending order of the exponents of \(\beta\).
Polar decomposition and \(\alpha(X)=X^{-1}\) make the law of \(H\) symmetric, without integrating \(H\).
Its odd clipping has trace zero.
I checked [FK52, pp. 521–524](../../literature/pdf/FK52.pdf#page=2), including Theorem 1(1) and the traced logarithmic derivative in Lemmas 2–3.
For the positive path \(e^{tA^*}e^B e^{tA}\) with \(B=B^*\), cyclicity gives derivative \(2\operatorname{Re}\varphi(A)\) of the traced logarithm in any finite tracial algebra.
This justifies the finite-trace adaptation for the bounded invertible factors of \(Z_T\).

Each clipped difference vanishes on the corresponding translated middle spectral projection.
Telescoping therefore costs at most \(3p_T\) in rank.
The spectral space of \(|Z_T|\) strictly below eight intersects \(\ker(Z_T-8I)\) trivially by the strict norm inequality on every nonzero vector there.
Writing \(q\) for its trace gives \(q\le3p_T\) and
\[
  0=\varphi(\log|Z_T|)\ge-3Tq+3d(1-q).
\]
Thus each strict tail has mass \(p_T/2\ge d/(6(T+d))\), even with atoms at the cutoffs.
Integration gives infinite first moments on both sides.
For an \(n\)-square rational regular-closure input, C516 (1) takes the lower tail with summed mass at least \(n p_T/2\) into the positive spectrum of one fixed integral matrix up to \(e^{-T}/\sqrt{1+e^{-2T}}\).
The closed upper endpoint only enlarges the tested mass.
Zero padding leaves it unchanged and integration gives divergence off zero.
The finitely generated support subgroup preserves this law, so a single fixed template suffices.

### Bounded realizations and short relations

For the proposed six entries the two row ratios are \(X\) and \(\alpha(X)^{-1}=X\).
In the three columns, \(\widetilde\beta(B)\) takes the values \(Y,\ Y\beta^2(Y),\ I\), precisely \(YB\) by cyclically rotating the unit product.
For the invariant left denominator \(D\) one has \(D^{-1}AA^*D^{-1}\le D^{-1}\le I\), and the right denominator gives the same estimate with \(B^*B\).
Both multipliers are affiliated units and cancel on the respective sides of the ratios.
The converse uses constancy of the ratio so the lifted actions restrict to the original actions on it.
For a matrix over the rational regular closure invertible in the affiliated algebra, each initial column block has zero kernel.
Its Gram matrix is invertible there, hence successive scalar Schur pivots are units.
Their inverses belong to the regular closure by relative inversion, giving the matrix inverse by Gram elimination.
The group actions commute with taking relative inverses.

The two branches of the involution match half the source weight with the entire target weight, and the unused bottom slots have equal weights.
The recurrence \(u_h-2u_{h-1}=3d\) and the sign reversal give both identities.
For \(u_h\le T<u_{h+1}\) the positive mass is \(2^{-h-1}/3\), comparable to \(1/T\) for large \(T\), and symmetry gives the other tail.
The two logarithmic differences are \(F\) and \(F-d\), since the maximum subtracted from \(b\) is invariant.
Integrability of either logarithm would contradict the tail estimate.
The extra independent invariant multipliers give continuous conditional laws because the old factors are strictly positive.
The comparison with C1327 uses the product \(\alpha(A)\beta(B)=AB/2\) after common scaling.

Two involutions would give the impossible translation by \(\log 4\).
Under the reversing relation, \(\alpha(RQP)=(PRQ)^{-1}=1/8\) contradicts preservation of eight.
Under commutation, \(PQR=1/8\) and \(R=8P^{-1}Q^{-1}\) give \(PQ=2^{-6}QP\).
C1328 (3) then gives \(\liminf I_T(P)^2/T\ge6d/16\) by equality of the laws.
For finite supports the regular balanced pairs identify equivariantly with the group by multiplication.
Both maps on finite columns are injective, so C1334 would make \(2^{-6}\) a root of unity.
For group automorphisms, direct augmentation of a finite-support \(X\) would give \(D=D^3=8I\) and \(D^2=I\), also impossible.

### The three rows and the group

On affiliated columns the first two substitutions give \(v_1=Xv_0/2\) and \(v_2=\beta(X)Xv_0/4\).
The third imposes exactly \((\beta^2(X)\beta(X)X-8I)v_0=0\).
The inverse column maps identify the two kernel projections up to equivalence by polar decomposition, with the summed trace on the three-row side.
For injective \(u\) the resulting nullity is at most one, and equality forces the scalar kernel projection to be the identity.
Factoring \(s\) copies through width \(r\) gives nullity at least \(3-r/s\) per copy.
Thus \(r<2s\) is impossible under injectivity and \(r=2s\) forces (1).
The same reasoning applies to the stated equivariant quotient test, requiring integral nullity for the larger widths.

For \(K=\|u\|\) truncate \(\alpha(u)^{-1}\) at \(e^T/K\) on the right.
The truncated product has no singular values strictly above \(e^T\).
The discarded product costs at most \(\tau_\Gamma\mathbf1_{(0,Ke^{-T})}(|u|)\) in rank by polar inversion and trace preservation.
C1192 (5) applied to the upper tail gives (5) of C1922 from (3).
The fixed shift \(\log K\) does not affect divergence.

Under [complex strong Atiyah](../../tasks/Yin_T_A0001_v1.md#contract), nonzero \(u\) has nullity strictly below one and hence zero.
Integral nullity of the three-row matrix then suffices for every \(r<3s\).
If the universal conjecture fails, the conditional **matrix** in C1114 gives a torsion-free witness, possibly elsewhere, since its lower bound \(a t^{-1+10^{-10}}\) has divergent integral.
This case distinction uses only the rank inequality for the complex factors and keeps the original \(u\) integral.

### Characteristic zero and congruences

Augmentation has determinant \(-7\epsilon(u)^3\), and an invertible image in dimension \(m\) would require \(3sm\le rm\).
In an equivariant torsion-free abelian quotient a nonzero primitive image has nonzero reduction modulo two, as do both translates.
Their product survives in a Laurent polynomial ring containing all supports, proving nonvanishing of the determinant in characteristic zero.
For an actual rational kernel column, separate primitive normalization of the input and the cleared column leaves at least one nonzero coordinate annihilated modulo two by a nonzero translate.
The same reasoning works for the scalar discrepancy.
C755 concerns the distinction between such scalar zero divisors and rectangular matrix factorizations.

C1091 supplies a single diffuse group for all moduli, hence a torsion-free group since a nontrivial finite cyclic subgroup has no extremal point.
Each amalgamation uses injective maps of the infinite cyclic group.
I checked [DW13 v3, pp. 22–25](../../literature/pdf/DW13--arxiv-v3.pdf#page=22), in particular Corollary 3.9, Example 3.11 and Remark 3.13, for vertex embeddings and reduced words.
Cyclically reduced alternating words of length at least two retain that length multiplied by the power, so finite-order elements must be conjugate into a factor.
The finite stages embed, and the union presentation permits the two permutations of the new factors even when cyclic subgroups in the base overlap.
Every summand \(1-g\) in each of the six positions uses a copy of the same factorization at the chosen modulus.
Taking \(M/N\) below any prescribed positive ratio divided by \(6l\) gives the required bound.
The overgroup is independent of the modulus and the right-coset decomposition preserves the original spectral laws.

For the free abelian input the six labels are distinct by reduced words in the free product.
The nonzero Laurent determinant has Haar-null zero set by the stated fiber argument, and the cyclic input has only an integrable logarithmic singularity.
Full regular rank persists in the overgroup and rules out every complex factorization through a smaller width.

### The certificate

I checked [Krick, Pardo and Sombra, arXiv:math/9911094v1, Theorem 1, p. 2](../../literature/pdf/KPS01--arxiv.pdf#page=2) and the coefficient-height convention there.
A rational basis chosen from the collected equations preserves the complex zero set and retains the given modular solution without any division modulo \(b\).
The extra square makes the actual maximum degree \(d_0\) lie in \([2,D]\), even for constant input equations.
There are at most \(S\) equations after adjoining it and the height stays at most \(\log M\).
The term printed as \((n+7)\log(n+1)\,d_0\) in the source is bounded by \((n+7)D\log((n+1)D)\) in (6).
A nonzero integer certificate would have absolute value strictly below \(b\) but vanish modulo \(b\), impossible for composite moduli as well.
Complex evaluation preserves all label products.
An error supported on the specified rows and columns splits into the row part and the remaining column part, factoring through widths \(a\) and \(c\), respectively.
The strict deficit survives because \(r+a+c<3s\).

In the signed linear parametrization the variable terms have degree two and the target contributes only constants.
The multiplicity per entry and label bounds each quadratic coefficient including collisions of monomials.
For fixed \(p\) the right side is \(O_p(1+\log M)\).
In the growing range, \(2^{p+1}\le2(\log b)^{1-\eta}\) and the remaining factors grow at most polynomially in \(1+\log\log b\), still giving \(o(\log b)\).
Consequently the example cannot have bounded residue counts and bounded product multiplicities along any sequence with \(b\to\infty\).

### Sources and limits

I accept the stated arithmetic certificate and amalgam normal form at the inspected scopes without auditing their full source proofs.
I checked the bounded invertible determinant argument directly.
For the unchanged project inputs I checked the selected decisions, their relevant arguments and the independent review scopes in [R166](Yin_R_A0166_v1.md#maximal-rank-fibers), [R340](Yin_R_A0340_v1.md#whole-finding), [R459](Yin_R_A0459_v1.md#finding), [R707](Yin_R_A0707_v1.md#finding), [R1048](Yin_R_A1048_v1.md#finding), [R1068](Yin_R_A1068_v1.md#finding), [R1143](Yin_R_A1143_v1.md#finding), [R1281](Yin_R_A1281_v1.md#finding) and [R1287](Yin_R_A1287_v1.md#finding).
I reuse that coverage only for the applications below, including the underlying constructions in C1091 and C1114.
The closing comparisons with C1222, C1906 v2, C1908 and C1917 supply no additional premise.
I found no unresolved source issue for these uses.
This review makes no Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1922 v1 proposal](../../claims/Yin_C_A1922_v1.md#decision-initial) | Fixed proposal of 2026-12-26T07:54 UTC with the indicated inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1922_v1.md#statement) | All tracial, group, factorization and modular assertions with their quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1922_v1.md#argument) | Whole argument through (1)–(6), both directions on six copies, examples, exclusions, quotient tests, size estimates and limitations. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Finite tracial multiplicativity on bounded invertible clips. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#decision-maximal-fiber) | Scalar Gram pivots for actual matrix inverses in the rational regular closure. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Fixed integral graph matrix, positive lower tail and summed trace. |
| [Finding](#finding) | [C1328](../../claims/Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Equation (3) with exponent six times the logarithm of two and identical laws. |
| [Finding](#finding) | [C1334](../../claims/Yin_C_A1334_v1.md#decision-reviewed-balanced-products) | Regular balanced pairs, finite columns and scalar commutation. |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Kernel projections on affiliated columns, support equivalence and rank. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Conditional torsion-free integral matrix and amalgam normal form. |
| [Finding](#finding) | [C1192](../../claims/Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Rank perturbation of strict upper tails for affiliated inputs. |
| [Finding](#finding) | [C755](../../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Comparison of field domains with modular matrix factorizations. |
| [Finding](#finding) | [C1091](../../claims/Yin_C_A1091_v1.md#decision-reviewed-line-precision) | One torsion-free group, central infinite cyclic generator, arbitrary modulus and arbitrarily small width ratio. |
| [Finding](#finding) | [KPS01](../literature/KPS01/readme.md#integer-certificate) | Theorem 1 in arXiv v1 with the selected equations, added variable, coefficient height and degree bounds. |
