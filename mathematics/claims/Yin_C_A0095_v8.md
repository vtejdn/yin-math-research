---
author: Yin
---

# Normality on the full triangle-generator span

## Statement

Let \(\Gamma\) be the actual Gardam group with the triangle presentation and complete rewriting system of [C105 v2](../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system).
Write capital letters for inverses and set
\[
             S=(a,b,d,e,f,g,A,B,D,E,F,G).
\]
For arbitrary complex coefficients, including zeros, put \(D=\sum_{p\in S}z_pp\).
Then
\[
             [D,[D,[D,D^*]]]=0
                 \quad\Longrightarrow\quad [D,D^*]=0.
 \tag{1}
\]
The proof below supplies the remaining case \(z_c=z_C=0\) in the fourteen-letter alphabet.

The accepted [C95 v7 decision](../claims/Yin_C_A0095_v7.md#decision-reviewed-sign-strata) already proves normality for every genuine-adjoint triple solution with \((z_c,z_C)\ne(0,0)\), and on each pure positive or negative generator stratum with arbitrary zeros.
Consequently (1), together with precisely that accepted input, proves the same normality implication for every complex element supported on all fourteen generators, allowing arbitrary zero coefficients.
That corollary does not assert normality for all group-ring elements or exclude arbitrary finite annihilators.

The actual product equalities and distinctness used in the coefficient arrays rely on the complete word-problem conclusion selected in [C105 v2](../claims/Yin_C_A0105_v2.md#decision-exact-balls).
No bounded unique-product conclusion from that Claim is used.
The full-alphabet output is a cross-check, not an unproved premise for the independently constructed twelve-letter integer rows.

## Argument

### Exact fixed-input calculation

Initially use independent commuting variables and write
\[
 D_z=\sum_{p\in S}z_pp,\qquad
 Y_w=\sum_{p\in S}w_pp^{-1},\qquad
 H=[D_z,Y_w],\qquad
 \mathcal E=\operatorname{ad}_{D_z}^{3}(Y_w).
\]
The [native program](../computations/programs/Yin_J_A0005/mixed_twelve_probe.py) fixes the literal label order `abdefgABDEFG`.
It constructs every coefficient in the actual group and retains both complete integer arrays.

| Quantity | Exact value |
| --- | ---: |
| Bidegree-\((3,1)\) columns | 4368 |
| Bidegree-\((1,1)\) columns | 144 |
| Raw \(\mathcal E\) occurrences | 82944 |
| Raw \(H\) occurrences | 288 |
| Nonzero \(\mathcal E\) rows | 3096 |
| Nonzero \(H\) rows | 80 |
| Rational \(\mathcal E\)-row rank | 2326 |
| Appearing-variable square targets | 192 |
| Exact memberships | 150 |
| Exact nonmemberships | 42 |
| Unfinished targets | 0 |

The direct four-term expansion of \(\mathcal E\) agrees with three recursive commutators.
The complete \(H,\mathcal E\) arrays also agree with the available frozen fourteen-letter output after setting the \(c,C\) coefficients in both independent vectors to zero.
The selected full-alphabet indices are \(0,1,3,4,5,6,7,8,10,11,12,13\), with all indices zero-based.
The all-ones vector gives a full-support selfadjoint element because \(S\) is inverse-closed; the two arrays evaluate to zero coefficientwise.
No nonzero \(\mathcal E\)-row is a single monomial.

For each coefficient \(H_h\), every target \(z_i^2H_h\) whose unstarred variable \(z_i\) occurs in that coefficient is tested over \(\mathbb Q\).
Sixty successful targets are multiples of one original row and ninety use complete sparse rational elimination.
Every one of the 150 combinations is retained through the original integer rows and reconstructed.
Each of the 42 nonmembers has an explicit rational functional annihilating all 3096 original rows and pairing nontrivially with its target.
The native `targets` array gives these certificates under the exact keys `(H_word,z_index)`.
A failed linear certificate is not a coefficient assignment or a nonnormal solution.

### Combining the two outputs of an inverse pair

The integer rows verify
\[
                   H_{h^{-1}}(z,w)=H_h(w,z)
\]
for every nonzero output, since their coefficients are real integers.
Under the genuine-adjoint specialization \(w=\overline z\), this gives
\[
                   H_{h^{-1}}(z,\overline z)
                     =\overline{H_h(z,\overline z)}.
 \tag{2}
\]
It is also the coefficient identity of the selfadjoint element \([D,D^*]\).

Suppose \(\mathcal E(z,\overline z)=0\).
For an inverse pair, let \(T\) contain every variable index having a successful square certificate at either output.
If any \(z_i\) with \(i\in T\) is nonzero, its certificate forces the corresponding output coefficient to vanish; (2) then makes both vanish.
If instead all those \(z_i\) are zero, both coefficients still vanish provided every monomial \(z_jw_k\) of one row has \(j\in T\) or \(k\in T\).
Indeed \(w_k=\overline{z_k}\), so every such monomial is then zero.
This criterion permits zero coefficients everywhere and makes no division by a coefficient that may vanish.
It uses genuine-adjoint conjugacy and does not prove the same implication for independent \(w\).

Thirty inverse pairs already have one side with every occurring unstarred-variable square certified.
Their complete list follows; all displayed certificates are in the native target array.
Each displayed monomial contains one of the indicated unstarred variables, so the preceding argument applies even without combining the two sides.

| Representative | Inverse | Exact coefficient | Certified square variables |
| --- | --- | --- | --- |
| \(A\) | \(a\) | \(z_{f}w_{G}-z_{g}w_{F}\) | \(f,g\) |
| \(AE\) | \(ea\) | \(z_{A}w_{e}-z_{E}w_{a}\) | \(A,E\) |
| \(AF\) | \(fa\) | \(z_{A}w_{f}-z_{F}w_{a}\) | \(A,F\) |
| \(BA\) | \(ab\) | \(-z_{A}w_{b}+z_{B}w_{a}\) | \(A,B\) |
| \(BD\) | \(db\) | \(z_{B}w_{d}-z_{D}w_{b}\) | \(B,D\) |
| \(eb\) | \(BE\) | \(-z_{b}w_{E}+z_{e}w_{B}\) | \(b,e\) |
| \(gb\) | \(BG\) | \(-z_{b}w_{G}+z_{g}w_{B}\) | \(b,g\) |
| \(DB\) | \(bd\) | \(-z_{B}w_{d}+z_{D}w_{b}\) | \(B,D\) |
| \(DE\) | \(ed\) | \(z_{D}w_{e}-z_{E}w_{d}\) | \(D,E\) |
| \(DF\) | \(fd\) | \(z_{D}w_{f}-z_{F}w_{d}\) | \(D,F\) |
| \(DG\) | \(gd\) | \(z_{D}w_{g}-z_{G}w_{d}\) | \(D,G\) |
| \(EA\) | \(ae\) | \(-z_{A}w_{e}+z_{E}w_{a}\) | \(A,E\) |
| \(be\) | \(EB\) | \(z_{b}w_{E}-z_{e}w_{B}\) | \(b,e\) |
| \(ED\) | \(de\) | \(-z_{D}w_{e}+z_{E}w_{d}\) | \(D,E\) |
| \(EF\) | \(fe\) | \(z_{E}w_{f}-z_{F}w_{e}\) | \(E,F\) |
| \(F\) | \(f\) | \(-z_{a}w_{G}+z_{g}w_{A}\) | \(a,g\) |
| \(FD\) | \(df\) | \(-z_{D}w_{f}+z_{F}w_{d}\) | \(D,F\) |
| \(FG\) | \(gf\) | \(z_{F}w_{g}-z_{G}w_{f}\) | \(F,G\) |
| \(G\) | \(g\) | \(z_{a}w_{F}-z_{f}w_{A}\) | \(a,f\) |
| \(GA\) | \(ag\) | \(-z_{A}w_{g}+z_{G}w_{a}\) | \(A,G\) |
| \(bg\) | \(GB\) | \(z_{b}w_{G}-z_{g}w_{B}\) | \(b,g\) |
| \(cA\) | \(aC\) | \(-z_{d}w_{g}+z_{G}w_{D}\) | \(d,G\) |
| \(bC\) | \(cB\) | \(-z_{a}w_{f}+z_{F}w_{A}\) | \(a,F\) |
| \(dB\) | \(bD\) | \(z_{d}w_{b}-z_{B}w_{D}\) | \(d,B\) |
| \(bE\) | \(eB\) | \(z_{b}w_{e}-z_{E}w_{B}\) | \(b,E\) |
| \(cD\) | \(dC\) | \(-z_{a}w_{g}+z_{G}w_{A}\) | \(a,G\) |
| \(eC\) | \(cE\) | \(-z_{f}w_{g}+z_{G}w_{F}\) | \(f,G\) |
| \(fC\) | \(cF\) | \(-z_{a}w_{b}+z_{B}w_{A}\) | \(a,B\) |
| \(cG\) | \(gC\) | \(-z_{e}w_{f}+z_{F}w_{E}\) | \(e,F\) |
| \(eD\) | \(dE\) | \(z_{e}w_{d}-z_{D}w_{E}\) | \(e,D\) |

The remaining nine nonexceptional pairs do not have a complete square family on either individual side.
Nevertheless the union of the successful variables in the next table meets every monomial in its displayed row, through its unstarred or conjugate variable.
The formal transpose identity supplies the opposite polynomial.
The last two columns retain all thirty failed targets on these nine pairs rather than replacing them with stronger independent-variable claims.

| Pair \(h,h^{-1}\) | Exact \(H_h\) | Members at \(h\) | Members at \(h^{-1}\) | Nonmembers at \(h\) | Nonmembers at \(h^{-1}\) |
| --- | --- | --- | --- | --- | --- |
| \(aB,bA\) | \(z_{a}w_{b}-z_{b}w_{g}-z_{B}w_{A}+z_{G}w_{B}\) | \(a,G\) | \(g,A\) | \(b,B\) | \(b,B\) |
| \(aE,eA\) | \(z_{a}w_{e}-z_{E}w_{A}\) | \(a\) | \(A\) | \(E\) | \(e\) |
| \(aF,fA\) | \(z_{a}w_{f}-z_{e}w_{b}+z_{B}w_{E}-z_{F}w_{A}\) | \(a,e\) | \(A,E\) | \(B,F\) | \(b,f\) |
| \(aG,gA\) | \(z_{a}w_{g}-z_{d}w_{b}+z_{B}w_{D}-z_{G}w_{A}\) | \(B,G\) | \(b,g\) | \(a,d\) | \(A,D\) |
| \(bG,gB\) | \(z_{b}w_{g}-z_{G}w_{B}\) | \(G\) | \(g\) | \(b\) | \(B\) |
| \(dF,fD\) | \(z_{d}w_{f}-z_{F}w_{D}\) | \(F\) | \(f\) | \(d\) | \(D\) |
| \(dG,gD\) | \(z_{d}w_{g}-z_{f}w_{d}+z_{D}w_{F}-z_{G}w_{D}\) | \(f,G\) | \(g,F\) | \(d,D\) | \(d,D\) |
| \(eF,fE\) | \(-z_{a}w_{e}+z_{e}w_{f}+z_{E}w_{A}-z_{F}w_{E}\) | \(a,F\) | \(f,A\) | \(e,E\) | \(e,E\) |
| \(fG,gF\) | \(-z_{d}w_{e}+z_{f}w_{g}+z_{E}w_{D}-z_{G}w_{F}\) | \(d,f\) | \(D,F\) | \(E,G\) | \(e,g\) |

For these nine pairs the respective union sets are
\[
 \{a,g,A,G\},\ \{a,A\},\ \{a,e,A,E\},\ \{b,g,B,G\},
 \{g,G\},\ \{f,F\},\ \{f,g,F,G\},\ \{a,f,A,F\},\ \{d,f,D,F\}.
\]
Inspection of the displayed polynomials proves the monomial condition exactly.
The native `genuine_adjoint_joint_square_cover` additionally records all 39 covered pairs, their successful target keys and a variable meeting each monomial.
Thus all 78 coefficients at those outputs vanish.

### The exact two-coefficient residual

The only pair left by the square certificates is \(C,c\).
Its polynomials are
\[
 \begin{aligned}
 H_C&=-z_aw_B+z_bw_A+z_dw_G+z_ew_F-z_fw_E-z_gw_D,\\
 H_c&= z_Aw_b-z_Bw_a-z_Dw_g-z_Ew_f+z_Fw_e+z_Gw_d.
 \end{aligned}
 \tag{3}
\]
All six tested squares \(a,b,d,e,f,g\) at \(C\), and all six \(A,B,D,E,F,G\) at \(c\), are exact nonmembers.
Together with the thirty failures in the preceding table, these are all 42 nonmembers.
No additional square certificate at these two rows is claimed.

Under the genuine adjoint, write
\[
                  \alpha=H_C(z,\overline z),\qquad
                  \beta=H_c(z,\overline z)=\overline\alpha.
\]
The preceding 39-pair argument gives the actual group-ring equality
\[
                      H=[D,D^*]=\alpha C+\beta c.
 \tag{4}
\]
Since \(\mathcal E=[D,[D,H]]\), the original triple relation now implies
\[
                [D,[D,\alpha C+\beta c]]=0.
 \tag{5}
\]
This substitutes a consequence of the completed coefficient system into that same system; it changes neither the support of \(D\) nor the original group.

### Six residual coefficients close the proof

Keep \(\alpha,\beta\) independent for the following coefficient identity.
The fixed residual expansion is
\[
 R=D_z^2(\alpha C+\beta c)
       -2D_z(\alpha C+\beta c)D_z
       +(\alpha C+\beta c)D_z^2.
 \tag{6}
\]
The program collects all \(3\cdot12^2\cdot2=864\) occurrences into 442 nonzero rows on a 156-column basis for \(z_i z_j\alpha,z_i z_j\beta\).
Its direct construction agrees with two recursively constructed commutators.
After substituting the original polynomials \(H_C,H_c\) for the two parameters, the entire resulting array agrees with two recursive commutators applied to precisely those two original \(H\)-rows.
Thus the residual calculation is tied to the original integer system, not to an unrelated auxiliary group model.

Six rows of (6) have the following exact form.

| Output normal word | Unique raw contributing word | Exact coefficient of \(R\) |
| --- | --- | --- |
| \(aaC\) | \(aaC\) | \(\alpha z_a^2\) |
| \(beB\) | \(bCb\) | \(-2\alpha z_b^2\) |
| \(dbD\) | \(dCd\) | \(-2\alpha z_d^2\) |
| \(edE\) | \(eCe\) | \(-2\alpha z_e^2\) |
| \(ffC\) | \(ffC\) | \(\alpha z_f^2\) |
| \(ggC\) | \(ggC\) | \(\alpha z_g^2\) |

For each displayed output exactly one of the 864 raw occurrences normalizes to it.
The normalizations \(bCb=beB\), \(dCd=dbD\), \(eCe=edE\) and the absence of all other contributions are verified by the accepted complete rewriting system.
The native `residual_second_commutator` entry retains the full 156-column integer array and, separately for each of these six coefficients, its complete raw contributor list.
Each contributor list is re-collected independently and checked against the selected direct row.
No rank computation or new solver is used for these six identities.

If \(\alpha\ne0\), equations (5) and (6) force
\[
                  z_a=z_b=z_d=z_e=z_f=z_g=0.
\]
Here the scalars are complex, so both \(\alpha\) and \(2\) can be cancelled and a zero square has zero base.
But every term of \(H_C\) in (3) contains one of these six unstarred coefficients, hence \(\alpha=0\), a contradiction.
Therefore \(\alpha=0\), and \(\beta=\overline\alpha=0\).
Equation (4) gives \(H=0\), proving (1) without any nonvanishing hypothesis on the coefficients.

Combining this case with the already accepted C95 v7 consequence covers the entire fourteen-generator complex span.
The use of conjugacy in (2) is essential to this proof.
The independent-second-vector problem is not resolved by these deductions.

### A short exact obstruction to the independent-variable square test

The 42 nonmembers remain valid despite the genuine-adjoint conclusion.
For a particularly short example, put
\[
 \ell(P)=[z_a z_b^2 w_F]P+[z_a z_B^2 w_f]P.
 \tag{7}
\]
The native separator for \(z_B^2H_{aF}\) has coefficient \(1\) at zero-based columns 154 and 760, and zero elsewhere.
It satisfies
\[
                       \ell(\mathcal E_q)=0\quad\hbox{for all }q,
             \qquad    \ell(z_B^2H_{aF})=1.
 \tag{8}
\]
Thus that target is outside the rational span of all original rows, even though its genuine-adjoint coefficient is forced to vanish by the two-sided argument above.

There is a direct group-ring check.
The actual relations give \(B=b^{-1}\), \(f=b^{-2}\) and \(F=b^2\).
The two group-ring coefficients of the monomials selected in (7), before extracting the output word, are
\[
             [b,[b,[a,b^{-2}]]],
             \qquad [b^{-1},[b^{-1},[a,b^2]]].
\]
The other positions of \(a\) vanish because \(b\) commutes with its powers.
Expanding the first expression gives
\[
 b^2ab^{-2}-2bab^{-1}+2b^{-1}ab-b^{-2}ab^2,
\]
and the second is its negative.
Their sum is zero, proving the first assertion of (8) at every output.
Since \(H_{aF}=z_aw_f-z_ew_b+z_Bw_E-z_Fw_A\), the second selected monomial appears in \(z_B^2H_{aF}\) with coefficient \(1\), while the first does not appear.
This proves the second assertion of (8).
The functional is not a coefficient evaluation, an independent-vector solution or a counterexample to normality.

### Native reproduction and retained limits

Run the native program with assertions enabled:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/mixed_twelve_probe.py
~~~

Python 3.10 or later and its standard library suffice.
The program imports the unchanged J5 normalizer and exact rational helpers in `generator_alphabet_probe.py`.
Its separate replaceable output is `mathematics/computations/outputs/Yin_J_A0005/mixed_twelve_probe.json`.
The default output path is derived from the native program location; `--output` selects another explicit path.
All original integer rows, bases, normalized group products, target statuses and certificates, complete rational echelon data, both inverse-pair covers, residual rows and six raw reconstructions are retained.
Sparse rational entries use `[index,numerator,denominator]`, with zero-based indices.

The optional cross-control requires the existing frozen `generator_alphabet_probe.json` output, or an explicit `--full-control-output` path.
It was available in the recorded run and the complete specialization agreed.
If absent, the program records `not_available` for that comparison; its own direct and recursive constructions still run and do not claim to reproduce the unavailable cross-control.

The first exact certificate attempt is capped at 120 seconds and 500000 stored nonzero entries, including original rows, residual evidence and certificate combinations.
The completed retained run processed all 3096 original rows and all 192 targets in about 8.18 seconds for that phase, with conservative accounting of 127460 nonzero entries and no cap reached.
The 864-term residual calculation is a fixed direct extraction after the joint cover, not an enlargement of the tested support or a new nonlinear search.
Resource stops are recorded as unfinished and never as mathematical nonmembership.

The development checks establish exact reconstruction within this fixed input.
The programs and results of earlier fixed-input tests are unchanged.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:29 |
| status | open |
| reason | The arbitrary-zero twelve-label theorem, combined inverse-pair certificates, six residual coefficients and full fourteen-generator consequence await independent whole-proof and native inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Genuine-adjoint normality on the full fourteen-generator complex span, allowing arbitrary zero coefficients, with the twelve-label case newly proved and the remaining coefficients supplied by accepted v7. |
| argument | [Argument](#argument) | Whole exact coefficient system, all 192 square outcomes, thirty-nine combined inverse pairs, the residual two coefficients and six exact isolating rows, direct separator and native limits. |
| dependency | [Exact group word decision](Yin_C_A0105_v2.md#decision-exact-balls) | Only equality and distinctness of the actual group normal forms used in the original and residual coefficient arrays. |
| dependency | [Accepted sign-stratum and nonzero-pair theorem](Yin_C_A0095_v7.md#decision-reviewed-sign-strata) | Exactly the previously accepted fourteen-label conclusion when at least one of c/C is nonzero, completing the corollary after the new mixed face is proved. |

### Decision reviewed-full-generator-span

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:40 |
| status | proved |
| reason | Independent complete mathematical and native review verifies the genuine-adjoint joint cover, exact residual contradiction and complementary v7 input, proving conditional normality on the full fourteen-generator complex span with arbitrary zero coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entire mixed twelve-label theorem and full fourteen-generator conditional normality corollary, allowing arbitrary zero coefficients. |
| argument | [Argument](#argument) | Whole exact coefficient calculation, all 192 target outcomes, thirty-nine combined inverse pairs, six residual coefficients, direct separator and native limits. |
| dependency | [Exact group word decision](Yin_C_A0105_v2.md#decision-exact-balls) | Only actual equality and distinctness of the normalized original and residual group products. |
| dependency | [Accepted complementary theorem](Yin_C_A0095_v7.md#decision-reviewed-sign-strata) | Exactly the previously accepted branch with at least one of c/C nonzero, combined with the new mixed-face result. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0282_v1.md#whole-finding) | Entire fixed proof, all tables and native code, independent reconstruction of original and residual arrays, every certificate and separator, and exact declared dependencies. |

## Current assessment

[Selected decision](#decision-reviewed-full-generator-span)
