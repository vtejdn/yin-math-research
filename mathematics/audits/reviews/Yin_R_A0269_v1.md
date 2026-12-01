---
author: Yin
---
# Five-label triple-commutator obstruction: independent review

## Whole finding

At 2026-12-01T20:30 UTC, an agent outside the development of C_A0095_v3 and normality_probe.py independently reviewed the complete [statement](../../claims/Yin_C_A0095_v3.md#statement), [argument](../../claims/Yin_C_A0095_v3.md#argument), fixed native program and its J documentation for Yin.
No D4, D6 or development messages were read, and the mathematical judgment was formed without consulting the candidate's assessment.
The existing presentation, normal-form and building inputs were inspected at the exact scopes identified below.
This review includes a complete independent native-program run and a separately implemented reconstruction of every integer coefficient row.

The polynomial identity at \(d^{-1}\), its genuine-adjoint specialization and the stated full-support exclusion are established.
No blocking mathematical error was found.
The normality implication is vacuous on this assigned full-support family because its premise never holds.
This finding does not turn that conclusion into exclusion of arbitrary finite annihilators, a classification of coefficient faces or completion of A0002 or the broader strategy.

### The actual group and the torsion-free background

The presentation identification in [C_A0105_v2](../../claims/Yin_C_A0105_v2.md#identifying-the-seven-triangle-presentation) fixes the two generators and gives \(d=ba^2b^{-2}\) in the seven-generator notation.
Thus its inverse is exactly \(b^2a^{-2}b^{-1}\), the literal word \(\mathtt{bbAAB}\).
The five input normal forms \(a,A,b,B,F\) are pairwise distinct, with \(bbf=1\) giving \(b^2=f^{-1}\).
The table is consequently computed in the actual group and uses five distinct basis labels.

The type-kernel torsion-free result is reused at its stated scope from [C_A0110_v1](../../claims/Yin_C_A0110_v1.md#finite-annihilators-and-reduction-of-coefficients).
For a finite-order element \(g\in\Gamma\), its cube belongs to that kernel and has finite order, so \(g^3=1\).
A remaining nonidentity torsion element would therefore have order three.
This argument alone does not establish torsion-freeness of all of \(\Gamma\).

The additional geometric input is the simply transitive, type-rotating vertex action on the complete CAT(0) triangle building recorded in [L_A0067](../../ledger/Yin_L_A0067_v1.md#the-group-and-the-biradial-convention) and used in [C_A0106_v2](../../claims/Yin_C_A0106_v2.md#combining-the-exceptional-and-nonexceptional-supports).
Its CM94 triangle-presentation hypotheses and source scope are retained in the independent [R_A0143_v2 finding](Yin_R_A0143_v2.md#whole-finding), including the exact published Section 1(b), pp. 348--349 input.
This review accepts that fixed geometric input rather than re-auditing the construction of the building or deriving it from the finite table.

The circumcenter of a finite orbit supplies a fixed point and an invariant smallest simplex.
An order-three permutation cannot act nontrivially on the two vertices of an edge, and fixing a vertex contradicts the free action.
It must therefore cyclically rotate a triangle.
Transitivity and conjugation move a vertex to the identity, making the conjugate a positive or negative edge generator.
There is no triangular relator \(ppp\).
If \(pp\) reduces by a triangle, its completion is a different one-letter generator, so \(p^3\) cannot be the identity; otherwise \(ppp\) is itself a nonempty normal word.
The negative case follows by inversion.
The independent finite check below also gave nonempty normal forms for each of the seven positive cubes.
This verifies the claimed torsion-free research setting with the building premise explicit.
The selected coefficient obstruction itself does not need torsion-freeness as an additional hypothesis once the exact group normal forms are available.

### Formal variables and the two native expansions

The usual complex group-algebra adjoint replaces each group label by its inverse and each coefficient by its complex conjugate.
Using independent variables \(z_i,w_i\) first is a polynomial construction over the integers; the required genuine-adjoint specialization is explicitly \(w_i=\overline{z_i}\).
The code preserves the original coefficient index of the starred factor when inverting its group word, including the two-letter label \(bb\).

Three left commutators with \(D_z\) give
\[
 \operatorname{ad}_{D_z}^3(D_w^\dagger)
 =D_z^3D_w^\dagger-3D_z^2D_w^\dagger D_z
   +3D_zD_w^\dagger D_z^2-D_w^\dagger D_z^3.
\]
For zero through three unstarred factors placed before the starred one, the coefficients are \(-1,3,-3,1\), exactly as implemented.
There are \(5^4\) ordered choices and four placements, hence 2500 occurrences before collecting.
The ordinary commutator has \(2\cdot5^2=50\) occurrences.
The coefficient variables commute while the group factors retain their order.
This gives the complete \(5\binom73=175\) monomials of bidegree \((3,1)\), and the 25 monomials of bidegree \((1,1)\).

The direct native expansion enumerates those complete ordered inputs and collects by both exact group normal form and the coefficient exponent data.
Its recursive construction starts from \(D_w^\dagger\), multiplies on the left and right by every label with opposite signs, and does this three times, normalizing intermediate products.
The exponents increase once at each commutator, while the single starred index remains unchanged.
Comparing the resulting sparse integer dictionaries checks every group row and monomial, not merely a rank or the selected entry.
Zero coefficients and empty rows are removed only after integer collection.
The selected-row reconstruction enumerates every one of the original 2500 occurrences again, rather than searching only the already selected literal word.

The basis order, column serialization, selected monomial and occurrences were checked against the documented label order \((a,A,b,B,bb)\).
The selected triple of unstarred indices is \((1,1,4)\), the nineteenth triple in zero-based lexicographic combination order, and its starred index is 2.
Thus its column is \(18\cdot5+2=92\), consistent with the displayed exponent vector \((0,2,0,0,1)\).
The monomial, rather than this integer column identifier, is the mathematical certificate.

### Exact native run and independent reconstruction

The [new native file](../../computations/programs/Yin_J_A0005/normality_probe.py) and the [normalizer](../../computations/programs/Yin_J_A0005/verify.py) were read.
The normalizer generates the cancellation and triangular rules and the unique inverse-positive interchange, then uses deterministic leftmost reduction.
The length and negative-before-positive ordering in the fixed normal-form proof ensures termination; the complete critical-pair check establishes confluence at its recorded scope.
Importing the verifier does not call its guarded main routine or its ball, appendix and unique-product computations.
No such default run, flag scan or enlarged-support test was performed here.

The complete small native program was run with assertions enabled and a distinct output path:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/normality_probe.py --output mathematics/computations/outputs/Yin_J_A0005/normality_probe_independent.json
~~~

It reproduced 326 nonzero E rows, sixteen nonzero H rows, 126 monomial E rows and 1759 distinct recorded normalizations, with both full expansion dictionaries equal.
The output was generated independently of the author's default output; no author result file was overwritten or used as an oracle.

A separate interactive implementation regenerated all 98 rules directly from the seven triangles and used iterative rightmost reduction.
It joined all 560 critical three-letter overlaps, checked all 1759 recorded group normalizations against that rightmost reducer, and confirmed the distinct five input labels and \(\mathtt{bbAAB}=D\).
The positive-generator cubes reduced respectively to \(aaa,bF,ccc,dA,eG,fff,ggg\), all nonempty.
The rule validity and presentation isomorphism retain their fixed mathematical proof; the finite overlap verification is a new bounded rerun, not a new verification of every older J5 calculation.

This separate implementation reconstructed all 2500 binomial E occurrences and all fifty H occurrences using integer binomial coefficients and its own coefficient dictionaries.
It also expanded every one of the eight uncollected left/right branches of three successive commutators for each ordered label choice, giving 5000 signed occurrences with coefficients \(\pm1\), without grouping intermediate commutators or inserting a coefficient 3.
After final normalization and collection, that expansion agreed with the separately built binomial expansion.
Every E and H integer row then matched the decoded native output, including zero cancellations and the full monomial labels.
No arithmetic function from normality_probe.py was imported by this checker.
Its replaceable checking result is `mathematics/computations/outputs/Yin_J_A0005/normality_probe_independent_checks.json`.
The fixed native generator, documented scope and explicit certificate below provide the retained reconstruction basis; the generated outputs are not separate formal input declarations.

### Exhaustiveness of the selected coefficient and specialization

Both the native run and the independent exhaustive placement check found exactly three occurrences with group normal form \(D=d^{-1}\).
All have literal word \(\mathtt{bbAAB}\).
The occurrence with unstarred indices \((4,1,1)\), starred index 2 and starred position 3 has coefficient \(+1\), and contributes \(z_{bb}z_A^2w_b\).
The occurrences with unstarred indices \((4,1,3)\), starred index 0 and starred positions 1 and 2 have coefficients \(+3\) and \(-3\), respectively, and contribute the same second monomial \(z_{bb}z_Az_Bw_a\).
There are no further normalizing words at this group element in the complete expansion.
The two second-monomial contributions cancel in the integers, leaving precisely
\[
 E_{d^{-1}}=z_A^2z_{bb}w_b.
\]
The presentation substitution independently identifies the selected group element; the exhaustive check supplies the distinct additional fact that there are no other contributions to its coefficient.

Specializing to \(z_g=c_g\), \(w_g=\overline{c_g}\) gives the coefficient \(c_{a^{-1}}^2c_{b^2}\overline{c_b}\).
All three factors are nonzero under the stated full-support hypothesis, so this coefficient is nonzero in \(\mathbb C\), and therefore the group-ring element E is nonzero.
The argument does not infer a genuine-adjoint solution from an independent-variable solution or use modular arithmetic to avoid complex conjugation.
It excludes the premise \(E=0\) itself on this full support; it does not prove a nonvacuous implication by solving for normality.

### Scope of the conclusion

The complete statement and argument, including the research-setting paragraph, are supported with the source and computation boundaries just recorded.
The selected finite monomial-certificate test is complete, but this review makes no separate strategy or Task-completion adoption.
The result is a fixed-support polynomial coefficient identity and its nonzero complex specialization.
No proper-face classification, quadratic row-space stage, nonlinear or Groebner solver, arbitrary finite-annihilator exclusion or larger-support search was performed or inferred.
The broader normality mechanism and the A0002 contract remain open.
The building theorem and earlier presentation sources remain accepted external/local inputs at their actual inspected scope, and are not certified anew by the integer computation.
This is an exact algebraic and computational proof review, not formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Target statement](../../claims/Yin_C_A0095_v3.md#statement) | Exact coefficient identity, nonzero full-support triple commutator and the vacuous-normality and finite-scope conclusions. |
| [Whole finding](#whole-finding) | [Target argument](../../claims/Yin_C_A0095_v3.md#argument) | Whole argument, accepted torsion-free background, both complete expansions, selected-row exhaustiveness, genuine-adjoint specialization and limits. |
| [Whole finding](#whole-finding) | [Native normality probe](../../computations/programs/Yin_J_A0005/normality_probe.py) | Complete new implementation and independent full run, all integer rows and the three-occurrence certificate. |
| [Whole finding](#whole-finding) | [Probe documentation](../../computations/programs/Yin_J_A0005/readme.md#separate-five-label-normality-probe) | Fixed five-label input, coefficient basis, exact command and output, stated counts and excluded further stages. |
| [Whole finding](#whole-finding) | [Normalizer implementation](../../computations/programs/Yin_J_A0005/verify.py) | Rule generation, inverse and normal_form, and import/main boundaries; older ball, appendix and unique-product routines were not run. |
| [Whole finding](#whole-finding) | [Presentation identification](../../claims/Yin_C_A0105_v2.md#identifying-the-seven-triangle-presentation) | Exact group identification, the substitution for d, and b squared equal to the inverse of f. |
| [Whole finding](#whole-finding) | [Normal-form theorem](../../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system) | Validity, termination and confluence of the actual group normalization; all critical overlaps and used normalizations were independently rechecked. |
| [Whole finding](#whole-finding) | [Type-kernel torsion-freeness](../../claims/Yin_C_A0110_v1.md#finite-annihilators-and-reduction-of-coefficients) | Only torsion-freeness of the type kernel, reducing possible finite order in Gamma to order three. |
| [Whole finding](#whole-finding) | [Building input](../../ledger/Yin_L_A0067_v1.md#the-group-and-the-biradial-convention) | Triangle-presentation incidence data and the accepted simply transitive, type-rotating vertex action; no other harmonic-analysis conclusions are used. |
| [Whole finding](#whole-finding) | [CAT(0) interface](../../claims/Yin_C_A0106_v2.md#combining-the-exceptional-and-nonexceptional-supports) | Complete CAT(0) building, finite-orbit circumcenter and invariant-simplex argument, applied with the additional order-three exclusion here. |
| [Whole finding](#whole-finding) | [Earlier independent geometric finding](Yin_R_A0143_v2.md#whole-finding) | Reused presentation and precise CM94 building-source acceptance; its girth, subgroup and unique-product computations are not rerun or imported into this conclusion. |
| [Whole finding](#whole-finding) | [CM94 source scope](../literature/CM94/readme.md#yin) | Published-edition and retained inspection context only; the original building-construction proof was not newly re-audited here. |
