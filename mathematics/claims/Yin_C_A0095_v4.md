---
author: Yin
---

# Normality on the selected symmetric six-term support

## Statement

Use the exactly presented Gardam group \(\Gamma\), with the two-generator and seven-triangle presentations identified in [C105 v2](../claims/Yin_C_A0105_v2.md#identifying-the-seven-triangle-presentation).
For
\[
 S_6=\{a,a^{-1},b,b^{-1},b^2,b^{-2}\},\qquad
 D=\sum_{g\in S_6}c_g g,\qquad c_g\in\mathbb C^\times,
\]
the exact coefficient identities below prove
\[
             [D,[D,[D,D^*]]]=0
                 \quad\Longrightarrow\quad [D,D^*]=0.
 \tag{1}
\]
The premise is nonempty.
For example,
\[
           D_0=a+a^{-1}+2b+2b^{-1}+3b^2+3b^{-2}
\]
has exactly this support and is selfadjoint, so its two displayed commutators vanish.
Unlike the [five-term test](../claims/Yin_C_A0095_v3.md#statement), this normality conclusion is not vacuous.

The result concerns this exact full support and the usual complex group-algebra adjoint.
It does not classify proper coefficient faces, exclude arbitrary finite annihilators of every element on these labels, or resolve the full [A0002 contract](../tasks/Yin_T_A0002_v1.md#contract).

## Argument

### Actual labels and polynomial rows

Write \(A=a^{-1}\), \(B=b^{-1}\), \(F=b^2\), and \(f=b^{-2}\).
The last two agree with the uppercase and lowercase seven-letter notation because \(bbf=1\).
The ordered six labels are \((a,A,b,B,F,f)\), all distinct by the established normal form.
For independent commuting coefficient variables set
\[
 D_z=\sum_{g\in S_6}z_g g,\qquad
 D_w^\dagger=\sum_{g\in S_6}w_g g^{-1},
\]
\[
 H=[D_z,D_w^\dagger]=\sum_h H_hh,
 \qquad
 E=\operatorname{ad}_{D_z}^3(D_w^\dagger)=\sum_g E_gg.
 \tag{2}
\]
Thus \(H_h\) has bidegree \((1,1)\), and \(E_g\) has bidegree \((3,1)\).
Their monomial spaces have dimensions 36 and \(6\binom83=336\), respectively.

The [native symmetric-support probe](../computations/programs/Yin_J_A0005/normality_symmetric_probe.py) collects the actual group normal forms of all 5184 occurrences in
\[
 D_z^3D_w^\dagger-3D_z^2D_w^\dagger D_z
           +3D_zD_w^\dagger D_z^2-D_w^\dagger D_z^3,
 \tag{3}
\]
and all 72 occurrences in \(H\).
It compares the entire result with three successive sparse commutators, normalizing intermediate products at each multiplication.
These two complete expansions agree over the integers.
There are 368 nonzero \(E\)-rows and sixteen nonzero \(H\)-rows.
No nonzero \(E\)-row consists of one monomial, as is also forced by the full-support selfadjoint control.

The sixteen \(H\)-rows can be displayed as eight pairs.
Each group word in this table is its actual seven-letter normal form; the third column has coefficient equal to minus the second column.

| Output \(h\) | \(H_h\) | Output with coefficient \(-H_h\) |
| --- | --- | --- |
| \(AF\) | \(z_Aw_f-z_Fw_a\) | \(g\) |
| \(BA\) | \(z_Bw_a-z_Aw_b\) | \(c\) |
| \(C\) | \(z_bw_A-z_aw_B\) | \(ab\) |
| \(G\) | \(z_aw_F-z_fw_A\) | \(fa\) |
| \(aB\) | \(z_aw_b-z_Bw_A\) | \(fC\) |
| \(aF\) | \(z_aw_f-z_Fw_A\) | \(bC\) |
| \(bA\) | \(z_bw_a-z_Aw_B\) | \(cF\) |
| \(cB\) | \(z_Aw_F-z_fw_a\) | \(fA\) |

All other \(H\)-rows vanish identically.
The output preserves the full integer coefficient vectors, not only this display.

### Sixteen exact linear certificates

The following are exact identities between coefficient polynomials of (2), after all actual group equalities and commuting coefficient monomials have been collected.
The last column equals the middle column multiplied by \(H_h\).
An expression such as \(E_{aaC}\) denotes the coefficient at the indicated group normal word in (3).

| \(h\) | Multiplier \(m_h\) | Identity \(m_hH_h=\cdots\) |
| --- | --- | --- |
| \(AF\) | \(z_A^2\) | \(E_{AAAF}\) |
| \(BA\) | \(z_A^2\) | \(E_{BAAA}\) |
| \(C\) | \(z_a^2\) | \(\tfrac13E_{aaC}\) |
| \(G\) | \(z_a^2\) | \(E_{aaG}\) |
| \(aB\) | \(z_a^2\) | \(E_{aaaB}\) |
| \(aF\) | \(z_a^2\) | \(E_{aaaF}\) |
| \(ab\) | \(z_a^2\) | \(-\tfrac13E_{aaC}\) |
| \(bA\) | \(z_A^2\) | \(E_{bAAA}\) |
| \(bC\) | \(z_a^2\) | \(-E_{aaaF}\) |
| \(c\) | \(z_A^2\) | \(-E_{BAAA}\) |
| \(cB\) | \(z_f^2\) | \(E_{cffB}\) |
| \(cF\) | \(z_A^2\) | \(-E_{bAAA}\) |
| \(fA\) | \(z_f^2\) | \(-E_{cffB}\) |
| \(fC\) | \(z_a^2\) | \(-E_{aaaB}\) |
| \(fa\) | \(z_a^2\) | \(-E_{aaG}\) |
| \(g\) | \(z_A^2\) | \(-E_{AAAF}\) |

For example, the first identity is
\[
                 E_{AAAF}=z_A^3w_f-z_A^2z_Fw_a,
\]
and the third is
\[
                 E_{aaC}=3z_a^2z_bw_A-3z_a^3w_B.
\]
The calculation reconstructs each selected identity directly from the original integer rows, rather than relying on an echelon rank or a claimed membership flag.
The native output also records every other successful quadratic multiplier, with its exact rational combination of original \(E\)-rows.

Now take \(z_g=c_g\), \(w_g=\overline{c_g}\), as required by the actual adjoint.
If the triple relation holds, every \(E_g\) vanishes.
All the selected multipliers are nonzero under the specified full-support hypothesis, and the rational factor \(1/3\) is valid over \(\mathbb C\).
The table therefore forces every nonzero coefficient polynomial \(H_h\) to vanish.
The complete list of \(H\)-rows then gives \([D,D^*]=0\), proving (1) by the precise [C95 v2 certificate criterion](../claims/Yin_C_A0095_v2.md#a-finite-certificate-without-characters).
No assertion treats the independent \(w\)-variables as freely chosen coefficients after the genuine-adjoint specialization.

### Full bounded test and verification

The program tests all 21 degree-two monomials \(z_rz_s\), with \(r\le s\), against every one of the sixteen nonzero \(H_h\).
This gives 336 exact rational row-space questions in the fixed 336-column space.
The row space of \(E\) has rank 112.
There are 160 memberships and 176 nonmembers.
Every \(H_h\) has at least one successful multiplier, which is exactly the sufficient condition; not every multiplier is required to succeed.
There is no uncovered \(H\)-coefficient and no failure of the overall certificate criterion.

For each echelon row, the program retains and reconstructs its rational combination of original \(E\)-rows.
Every original row is also reduced to zero by the resulting complete echelon system.
For every successful target, its recorded combination is independently summed against the original integer rows and checked equal to the full target coefficient vector.
For every failed target, a rational linear functional is constructed and checked to annihilate all original \(E\)-rows while pairing nontrivially with that target.
The latter functionals certify only the individual failed multiplier memberships.
They are not coefficient assignments, solutions of \(E=0\), or nonnormal genuine-adjoint elements.

The selfadjoint control has exact real coefficients \((1,1,2,2,3,3)\) in the stated label order.
The program evaluates every \(H\)- and \(E\)-row to zero on that control and separately checks that there is no nonzero monomial \(E\)-row.
All arithmetic is integral or rational, with no numerical tolerance or modular inference.
These are complete development self-checks for the stated computation; they do not supply independent mathematical acceptance.

### Native materials and stopping boundary

Run the new sibling program with assertions enabled:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/normality_symmetric_probe.py
~~~

Python 3.10 or later and its standard library suffice.
The default replaceable output is `mathematics/computations/outputs/Yin_J_A0005/normality_symmetric_probe.json`, derived from the program location.
It retains both monomial bases, all original integer rows, the actual 2110 group normalizations used, the selfadjoint control, the rational echelon basis with original-row combinations, all 336 target tests, and the sixteen selected certificates.
The ordered input labels are `a,A,b,B,bb,BB`, and all indices are zero-based.
Rational sparse entries are encoded as `[index,numerator,denominator]`.
No pre-existing output is required; the result can be regenerated from the native program and the unchanged exact normalizer.

The older five-label, flag and normalizer programs were not changed.
No proper support face, nonlinear coefficient problem, Groebner calculation, or enlarged support was investigated.
The fixed six-label normality unit ends with the successful nonvacuous certificate above; the full scalar domain problem remains open.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:46 |
| status | open |
| reason | The nonvacuous six-label normality theorem, sixteen exact polynomial certificates and complete rational multiplier test await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Normality of every genuine complex full-support solution of the triple relation on the specified six labels, with an explicit nonempty premise. |
| argument | [Argument](#argument) | Whole actual-word expansion, sixteen certificates, complex specialization and bounded exact computational evidence. |

### Decision reviewed-six-label-normality

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:53 |
| status | proved |
| reason | Independent whole-proof and native-program review verifies all sixteen certificates and all rational multiplier outcomes, establishing the nonvacuous full-support normality implication. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entire exact six-label, full-support normality implication with its nonempty premise and usual adjoint. |
| argument | [Argument](#argument) | Whole actual-word expansion, sixteen certificates, exact rational test, control and original finite-scope limits. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0271_v1.md#whole-finding) | Complete statement, argument, native implementation, independent polynomial reconstruction and all 336 rational outcomes. |

## Current assessment

[Selected decision](#decision-reviewed-six-label-normality)
