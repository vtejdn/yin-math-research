---
author: Yin
---

# A monomial obstruction on a five-term Gardam support

## Statement

Use the exactly presented Gardam group \(\Gamma\), with the two-generator and seven-triangle presentations identified in [C105 v2](../claims/Yin_C_A0105_v2.md#identifying-the-seven-triangle-presentation).
Let
\[
 S=\{a,a^{-1},b,b^{-1},b^2\},\qquad
 D=\sum_{g\in S}c_g g,\qquad c_g\in\mathbb C^\times.
\]
Then
\[
                       [D,[D,[D,D^*]]]\ne0.            \tag{1}
\]
More precisely, its coefficient at the seven-generator element \(d^{-1}\) is
\[
       \bigl([D,[D,[D,D^*]]]\bigr)_{d^{-1}}
                  =c_{a^{-1}}^2c_{b^2}\overline{c_b}.
 \tag{2}
\]
This is nonzero on the specified full support.
Consequently the proposed implication from the triple relation to normality is vacuous on this family: there is no full-support solution of its premise.

This completes the selected finite test in [the selected S10 investigation](../strategies/Yin_S_A0010.md#current-allocation).
It does not prove that every element on these five labels has no arbitrary finite annihilator, classify proper coefficient faces, or resolve the full [A0002 contract](../tasks/Yin_T_A0002_v1.md#contract).

## Argument

### The actual group and its torsion-free research setting

It is the same group described as torsion-free on Gardam's slide 12; one can also complete that point from retained local inputs as follows.
The type kernel is torsion-free by [C110 v1](../claims/Yin_C_A0110_v1.md#finite-annihilators-and-reduction-of-coefficients), using C108.
Thus a nonidentity finite-order element of \(\Gamma\) would have order three.
The [triangle-building input](../ledger/Yin_L_A0067_v1.md#the-group-and-the-biradial-convention), used at its exact CM94 scope in C106 v2, gives a simply transitive, type-rotating vertex action on the complete CAT(0) building.
The circumcenter argument already used there gives a fixed point of the finite cyclic group and an invariant smallest simplex.
An order-three element cannot act nontrivially on an edge, and fixing a vertex contradicts the free vertex action.
It must rotate a triangle.
Conjugating one of its vertices to the identity makes the element a positive or negative edge generator.
No positive generator has cube one: no relator is \(ppp\); when \(pp\) has a triangle completion it is a different generator, so \(p^3\) reduces first to \(r^{-1}p\ne1\), and otherwise \(ppp\) is irreducible.
The inverse case is the same.
This excludes the remaining finite order, with the retained building theorem remaining an explicit external input rather than a conclusion of a finite table.

### Exact input and coefficient expansion

Order the five input labels as \((a,a^{-1},b,b^{-1},b^2)\).
Their distinct seven-letter normal forms are \((a,A,b,B,F)\), where uppercase letters denote inverses and \(bbf=1\).
Introduce independent variables and set
\[
 D_z=z_a a+z_{a^{-1}}a^{-1}+z_b b+z_{b^{-1}}b^{-1}+z_{b^2}b^2,
\]
\[
 D_w^\dagger=w_a a^{-1}+w_{a^{-1}}a+w_b b^{-1}
                    +w_{b^{-1}}b+w_{b^2}b^{-2}.
\]
The polynomial group-ring expressions are
\[
 H=[D_z,D_w^\dagger],
 \qquad
 E=D_z^3D_w^\dagger-3D_z^2D_w^\dagger D_z
       +3D_zD_w^\dagger D_z^2-D_w^\dagger D_z^3.
 \tag{3}
\]
Every coefficient in \(E\) has bidegree \((3,1)\), so its monomial basis has \(5\binom73=175\) columns.
The \(H\)-basis has 25 columns.
All group products in (3) are evaluated in the actual group by the established exact normal form, rather than in a free group or a finite quotient.

The [separate native program](../computations/programs/Yin_J_A0005/normality_probe.py) enumerates all \(5^4\) ordered choices of three unstarred labels and one starred label, with the four positions and coefficients in (3).
This accounts for all 2500 occurrences, including repeated commuting coefficient monomials.
It collects group labels and coefficient monomials separately and retains every resulting integer row.
It also constructs the same entire expression by three successive commutators, collecting intermediate products after each multiplication, and checks exact equality of the two constructions.

### The selected output row

Exactly the following three occurrences among (3) have output normal form \(D\), meaning \(d^{-1}\).
All have the same literal two-generator word \(\mathtt{bbAAB}=b^2a^{-2}b^{-1}\).

| Term in (3) | Three unstarred labels, in order | Label whose inverse is starred | Coefficient monomial | Integer coefficient |
| --- | --- | --- | --- | --- |
| \(D_z^3D_w^\dagger\) | \(b^2,a^{-1},a^{-1}\) | \(b\) | \(z_{b^2}z_{a^{-1}}^2w_b\) | \(1\) |
| \(3D_zD_w^\dagger D_z^2\) | \(b^2,a^{-1},b^{-1}\) | \(a\) | \(z_{b^2}z_{a^{-1}}z_{b^{-1}}w_a\) | \(3\) |
| \(-3D_z^2D_w^\dagger D_z\) | \(b^2,a^{-1},b^{-1}\) | \(a\) | \(z_{b^2}z_{a^{-1}}z_{b^{-1}}w_a\) | \(-3\) |

The actual identification of this word follows directly from
\(d=ba^2b^{-2}\), one of the checked presentation substitutions in C105 v2.
The exhaustive coefficient expansion is needed additionally to ensure that no other word from these occurrences represents the same element.
The output preserves every group normalization used and this complete three-occurrence certificate.
The two last entries cancel exactly, leaving
\[
                         E_{d^{-1}}=z_{b^2}z_{a^{-1}}^2w_b.
 \tag{4}
\]
This selected row is column 92 of the program's zero-based 175-column basis, with integer coefficient one.
The basis and label order are retained in the output, so that number is not used as a substitute for the displayed monomial.

Now specialize \(z_g=c_g\), \(w_g=\overline{c_g}\), using the actual complex group-algebra adjoint.
Every factor in (4) is nonzero under the assigned full-support hypothesis, proving (1)--(2).
No claim of a genuine-adjoint solution is inferred from treating \(z,w\) as independent during the polynomial construction.

### Reproduction and limits

The [J5 normality section](../computations/programs/Yin_J_A0005/readme.md#separate-five-label-normality-probe) gives the command and complete encoding.
The maintained program uses only the Python standard library and the existing exact J5 normalizer.
Its replaceable output is `mathematics/computations/outputs/Yin_J_A0005/normality_probe.json`.
It contains all 326 nonzero \(E\)-rows, all sixteen nonzero \(H\)-rows, both monomial bases, 1759 distinct word normalizations used, and the selected row with its contributing occurrences.
There are 126 nonzero monomial \(E\)-rows; one suffices for the assigned conclusion.
The 2500 and fifty raw occurrence counts refer respectively to \(E\) and \(H\) before collecting.

The direct binomial expansion and the independently organized recursive commutators agreed on every coefficient.
The selected row was separately reconstructed from the recursive result and from its three occurrences.
All arithmetic was integral; there was no modular reduction, floating-point threshold, or inference from a rank summary.
These self-checks establish what was run and checked in this development context, not independent acceptance of the theorem or program.

The test stopped at the nonzero monomial row, as specified by the allocation.
No quadratic-multiplier row-space test, proper-face classification, Groebner calculation, genuine-adjoint nonlinear solver, or larger support search was performed.
The exact result (4) is valid as a polynomial identity, but the stated exclusion uses the assigned full-support assumptions.
The named C109 full-support criteria do not directly cover this mixed-type five-label input; no claim is made that every other retained rank method has been exhausted on it.

The selected five-term candidate therefore supplies no nonnormal triple-commutator solution and no counterexample to A0002.
The broader S10 mechanism remains quantified over other supports; this one excluded support does not settle it.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:24 |
| status | open |
| reason | The exact five-term coefficient identity and its native exhaustive certificate await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nonvanishing of the triple commutator on the stated exact support, via its displayed single coefficient, with no arbitrary-annihilator conclusion. |
| argument | [Argument](#argument) | Actual group interface, complete polynomial collection, selected-row certificate, genuine-adjoint specialization and all computation limits. |

### Decision reviewed-five-label-obstruction

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:39 |
| status | proved |
| reason | Independent full review and exact native reconstruction verify the coefficient identity and its nonzero full-support specialization, with the normality implication explicitly vacuous on this family. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entire fixed five-label coefficient identity and triple-commutator exclusion with its exact full-support restriction. |
| argument | [Argument](#argument) | Actual group and torsion-free background, full integer expansions, exhaustive three-occurrence certificate, genuine adjoint and finite scope. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0269_v1.md#whole-finding) | Complete statement, argument, native program and documentation; independently regenerated integer rows, normal forms and selected coefficient. |

## Current assessment

[Selected decision](#decision-reviewed-five-label-obstruction)
