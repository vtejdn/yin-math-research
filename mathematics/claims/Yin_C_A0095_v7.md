---
author: Yin
---

# Normality on the positive and negative generator strata

## Statement

Use the Gardam group \(\Gamma\), its seven-triangle presentation and the exact normal forms in [C105 v2](../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system).
For every
\[
                  D=\sum_{p\in\{a,b,c,d,e,f,g\}}z_p p,
                  \qquad z_p\in\mathbb C,
\]
including arbitrary zero coefficients, one has
\[
                  [D,[D,[D,D^*]]]=0
                       \quad\Longrightarrow\quad [D,D^*]=0.
 \tag{1}
\]
The same conclusion holds when \(D\) is supported on the seven inverse generators instead.
The proof uses exact coefficient certificates and the genuine-adjoint relation, not an inference from convolution injectivity of positive-generator sums.

For the full fourteen-label alphabet, this also resolves the two strata in which exactly one of the coefficients at \(c,C=c^{-1}\) is nonzero.
Together with [C95 v6](../claims/Yin_C_A0095_v6.md#statement), it proves normality under the triple relation whenever at least one of those two coefficients is nonzero.
It does not settle the entire remaining twelve-label face where both vanish, or the independent-second-coefficient problem on the full alphabet.
No additional investigation of that face is performed here.

## Argument

The exact group coefficient calculation uses the complete rewriting system and word-problem conclusion selected in [C105 v2](Yin_C_A0105_v2.md#decision-exact-balls).
It uses that conclusion only for equality and distinctness of the actual group normal forms.
The final fourteen-label deduction additionally uses the [accepted C95 v6 decision](Yin_C_A0095_v6.md#decision-reviewed-alphabet-normality): its six universal coefficient identities apply even when coefficients vanish, and its normality theorem handles the branch where both designated coefficients are nonzero.
The mention of C107 below identifies a checked control and supplies no unproved premise to the arbitrary-coefficient argument.

### Exact positive-support calculation

Work first with independent commuting variables and write
\[
 D_z=\sum_{p\in\{a,b,c,d,e,f,g\}} z_p p,
 \qquad Y_w=\sum_{p\in\{a,b,c,d,e,f,g\}} w_p p^{-1},
 \qquad H=[D_z,Y_w],\quad \mathcal E=\operatorname{ad}_{D_z}^3(Y_w).
\]
Write \(H_h,\mathcal E_q\) for their coefficient polynomials at actual group elements.
The [positive-alphabet program](../computations/programs/Yin_J_A0005/positive_alphabet_probe.py) fixes the literal input order `abcdefg` and constructs the entire integer coefficient arrays.
There are \(7\binom93=588\) bidegree-\((3,1)\) columns and 49 bidegree-\((1,1)\) columns.
It collects all \(4\cdot7^4=9604\) direct triple-commutator occurrences and all \(2\cdot7^2=98\) self-commutator occurrences.
The resulting arrays have 869 nonzero \(\mathcal E\)-rows and 36 nonzero \(H\)-rows.

The direct four-term expansion of \(\mathcal E\) agrees exactly with three recursive commutators, including normalization of every intermediate group product.
The complete arrays also agree with the positive-variable specialization of the available frozen fourteen-label output.
The all-ones coefficients give \(H=\mathcal E=0\), confirming the full positive-support normal control already present in [C107's biradial input](../claims/Yin_C_A0107_v1.md#statement).
This is checked coefficientwise and is not used as a proof for other coefficient vectors.
There is no nonzero monomial \(\mathcal E\)-row.

For each \(H_h\), the program tests \(z_p^2H_h\) for every unstarred variable \(z_p\) appearing in that row.
Each of the 36 rows has two such variables, so there are 72 exact rational membership questions.
The \(\mathcal E\)-row space has rank 513.
Sixty targets are members and twelve are exact nonmembers; none is unfinished.
Thirty \(H\)-rows have both square certificates, while six have neither.
All successful rational combinations are retained explicitly and were reconstructed against the original integer rows.
Every nonmember has a rational functional verified to annihilate all original \(\mathcal E\)-rows and pair nontrivially with the target.

The proof of (1) does not require the independent-variable all-squares test to succeed on those last six rows.
It uses the inverse-output pairing after the genuine-adjoint specialization.

### A complete cover by inverse output pairs

The following eighteen rows are representatives of all inverse pairs of nonzero \(H\)-outputs.
Both square targets indicated in each row are among the sixty verified memberships.
The exact rational combinations are retained by their `(H_word,z_index)` keys in the native output's `targets` array, with `z_index` given by the ordered letters `abcdefg`.
Each combination is expressed in the original integer \(\mathcal E\)-rows, not merely in a rank summary.
The separate `genuine_adjoint_inverse_pair_cover` array records this same complete cover.

| Output \(h\) | Exact coefficient \(H_h\) | Variables with successful square certificates | Inverse output \(h^{-1}\) |
| --- | --- | --- | --- |
| \(bA\) | \(z_bw_a-z_gw_b\) | \(b,g\) | \(aB\) |
| \(aC\) | \(z_aw_c-z_gw_d\) | \(a,g\) | \(cA\) |
| \(aE\) | \(z_aw_e-z_cw_g\) | \(a,c\) | \(eA\) |
| \(aF\) | \(z_aw_f-z_ew_b\) | \(a,e\) | \(fA\) |
| \(gA\) | \(z_gw_a-z_bw_d\) | \(b,g\) | \(aG\) |
| \(cB\) | \(z_cw_b-z_fw_a\) | \(c,f\) | \(bC\) |
| \(dB\) | \(z_dw_b-z_cw_d\) | \(c,d\) | \(bD\) |
| \(bE\) | \(z_bw_e-z_cw_b\) | \(b,c\) | \(eB\) |
| \(gB\) | \(z_gw_b-z_cw_f\) | \(c,g\) | \(bG\) |
| \(cD\) | \(z_cw_d-z_aw_g\) | \(a,c\) | \(dC\) |
| \(cE\) | \(z_cw_e-z_gw_f\) | \(c,g\) | \(eC\) |
| \(fC\) | \(z_fw_c-z_aw_b\) | \(a,f\) | \(cF\) |
| \(gC\) | \(z_gw_c-z_fw_e\) | \(f,g\) | \(cG\) |
| \(eD\) | \(z_ew_d-z_cw_e\) | \(c,e\) | \(dE\) |
| \(fD\) | \(z_fw_d-z_cw_a\) | \(c,f\) | \(dF\) |
| \(gD\) | \(z_gw_d-z_dw_f\) | \(d,g\) | \(dG\) |
| \(eF\) | \(z_ew_f-z_aw_e\) | \(a,e\) | \(fE\) |
| \(fG\) | \(z_fw_g-z_dw_e\) | \(d,f\) | \(gF\) |

The coefficient arrays verify the formal identity obtained by swapping \(z_i,w_i\):
\[
                      H_{h^{-1}}(z,w)=H_h(w,z).
 \tag{2}
\]
Here the coefficients of the polynomials are real integers.
After \(w_p=\overline{z_p}\), equation (2) becomes
\[
                      H_{h^{-1}}(z,\overline z)
                            =\overline{H_h(z,\overline z)},
 \tag{3}
\]
which is also the coefficient identity for the selfadjoint element \([D,D^*]\).
The program verifies (2) for every nonzero row and checks that the representatives and inverses in the table cover all 36 outputs.

To prove (1), assume \(\mathcal E(z,\overline z)=0\).
For a selected row write \(H_h=z_iw_j-z_kw_l\).
The retained two square certificates imply
\[
                         z_i^2H_h=0,
                         \qquad z_k^2H_h=0.
\]
If either \(z_i\) or \(z_k\) is nonzero, its square can be cancelled in \(\mathbb C\), forcing \(H_h=0\).
If both vanish, the displayed coefficient formula itself gives \(H_h=0\).
Thus all eighteen selected coefficients vanish without any nonvanishing hypothesis on \(z\).
Equation (3) makes the coefficients at their inverse outputs vanish as well.
The cover is complete, so \([D,D^*]=0\).
This is the zero-coefficient-safe proof of (1).

### The independent-variable failures remain exact

For clarity, the six rows with no successful square are

| Output | Coefficient polynomial | The two square variables tested | Covered inverse output |
| --- | --- | --- | --- |
| \(aG\) | \(z_aw_g-z_dw_b\) | \(a,d\) | \(gA\) |
| \(bG\) | \(z_bw_g-z_fw_c\) | \(b,f\) | \(gB\) |
| \(dF\) | \(z_dw_f-z_aw_c\) | \(a,d\) | \(fD\) |
| \(eA\) | \(z_ew_a-z_gw_c\) | \(e,g\) | \(aE\) |
| \(fA\) | \(z_fw_a-z_bw_e\) | \(b,f\) | \(aF\) |
| \(gF\) | \(z_gw_f-z_ew_d\) | \(e,g\) | \(fG\) |

All twelve tested targets in this table are outside the rational span of the \(\mathcal E\)-rows.
The proof above does not assert those missing identities; it uses genuine-adjoint conjugacy to their covered inverse coefficients.
It therefore supplies no conclusion here for arbitrary independent \(w\).

For example, define the integer coefficient functional
\[
 \ell(P)=3[z_az_f^2w_b]P+[z_bz_f^2w_g]P+3[z_f^3w_c]P.
 \tag{4}
\]
It annihilates every \(\mathcal E_q\), while
\[
                       \ell(z_f^2H_{bG})=-2.
 \tag{5}
\]
This is three times the corresponding normalized separator in the native output, at zero-based columns 176, 328 and 562.
It certifies an exact nonmembership, not a coefficient assignment or nonnormal solution.

One can check its annihilation directly in the group ring.
The relations give \(f=b^{-2}\), \(g^{-1}=af\) and \(c^{-1}=ba\).
Put \(T=\operatorname{ad}_f^2(a)\).
The group-ring coefficients of the three monomials selected in (4), before selecting an output group element, are respectively
\[
 [T,b^{-1}],\qquad 3[b,T]f,\qquad b[f,T].
\]
For the first, the commutation of \(f\) with \(b^{-1}\) removes the other positions of \(a\) in the iterated commutator.
For the second, the commuting derivations \(\operatorname{ad}_b\) and \(\operatorname{ad}_f\) give three equal terms, and \(\operatorname{ad}_f^2(af)=Tf\).
For the third, \(b\) commutes with \(f\), so it factors out of \(\operatorname{ad}_f^3(ba)\).
Their weighted sum under (4) is
\[
 3\big([T,b^{-1}]+[b,T]f+b[f,T]\big)=0,
\]
because \(bf=b^{-1}\).
Extracting any output coefficient proves annihilation of all rows.
The target \(z_f^2H_{bG}=z_bz_f^2w_g-z_f^3w_c\) gives \(1-3=-2\), proving (5).

### Negative generators and the one-nonzero-pair strata

For any group-ring elements \(D,Y\),
\[
                         [D,Y]^*=-[D^*,Y^*].
\]
Iterating this identity three times gives the exact sign
\[
          \big(\operatorname{ad}_D^3(D^*)\big)^*
                     =-\operatorname{ad}_{D^*}^3(D).
 \tag{6}
\]
If \(D\) is supported on inverse generators and satisfies the triple relation, then \(D^*\) is supported on positive generators and satisfies the same relation by (6).
Applying (1) to \(D^*\) gives normality of \(D\).
This proves the asserted negative-generator version with arbitrary zero coefficients.

Now take an arbitrary element on the full fourteen-label alphabet satisfying the genuine-adjoint triple relation.
If \(z_c\ne0\) and \(z_C=0\), the six universal coefficient identities in [C95 v6](../claims/Yin_C_A0095_v6.md#six-retained-coefficient-identities) still apply; those polynomial identities themselves have no support restriction.
Cancelling their common multiplier \(z_c^2\) gives
\[
             z_c\overline{z_{p^{-1}}}
                     =z_p\overline{z_C}=0
              \quad(p=a,b,d,e,f,g).
\]
Thus all inverse-generator coefficients vanish, including the already zero coefficient at \(C\), and the element belongs to the positive stratum just proved normal.

If \(z_c=0\) and \(z_C\ne0\), apply (6) to \(D^*\).
Its coefficient at \(c\) is \(\overline{z_C}\ne0\), while its coefficient at \(C\) is \(\overline{z_c}=0\).
The preceding case makes \(D^*\) positive and normal; hence \(D\) is negative and normal.
The case where both coefficients are nonzero is already [C95 v6](../claims/Yin_C_A0095_v6.md#statement).
Consequently every genuine-adjoint triple solution with \((z_c,z_C)\ne(0,0)\) is normal.
No complete result on the remaining mixed twelve-label face \(z_c=z_C=0\) is claimed, although its positive and negative subspaces are covered by (1) and (6).

### Native evidence and the bounded return

Run the native program with assertions enabled:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/positive_alphabet_probe.py
~~~

It uses Python 3.10 or later, the standard library, the unchanged J5 normalizer and the unchanged exact linear-algebra helpers in `generator_alphabet_probe.py`.
Its own replaceable output is `mathematics/computations/outputs/Yin_J_A0005/positive_alphabet_probe.json`.
It retains all integer rows, both bases, group normalizations, all 72 target certificates or separating functionals, the complete rational echelon basis and the genuine-adjoint inverse-pair cover.
Rational sparse entries use `[index,numerator,denominator]`, with zero-based indices.

If the full-alphabet output is available at its default location or the explicit `--full-control-output` path, the program compares its entire positive-variable specialization.
That comparison was available and passed in the present run.
Reproducing this comparison requires `generator_alphabet_probe.json` generated by the frozen `generator_alphabet_probe.py`, or the same full-alphabet output supplied with `--full-control-output`.
If it is absent in another checkout, the program records the control as unavailable rather than claiming that comparison; the positive direct and recursive constructions still run from their native inputs.
The programs for earlier tests and their outputs are unchanged.

The first exact certificate attempt was bounded by 120 seconds and 500000 stored nonzero entries, including certificate combinations.
It completed all 869 original rows and all 72 targets in about 0.79 seconds for the certificate phase, with conservative nonzero accounting of 19328 and no cap reached.
These are operational boundary observations, not error tolerances.
All sixty positive identities were reconstructed, all twelve separating functionals were checked against every original row, and every inverse coefficient relation and covering pair was verified.
No resource limit was interpreted as a mathematical verdict.

The proof of (1) is a direct deduction from those completed fixed-support results and selfadjointness of the genuine self-commutator.
No Groebner calculation, nonlinear solver, larger alphabet or new coefficient-face search was performed.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:04 |
| status | open |
| reason | The arbitrary-zero-coefficient positive and negative normality argument, inverse-pair certificate cover, exact independent-variable failures and fourteen-label consequence await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Genuine-adjoint normality on each seven-generator stratum with arbitrary zeros, the fourteen-label consequence when at least one of the c and inverse-c coefficients is nonzero, and the explicit unresolved mixed face. |
| argument | [Argument](#argument) | Whole exact coefficient calculation, eighteen-pair cover, all twelve linear-test failures and direct separator, adjoint sign, one-nonzero-pair deductions and native reproduction boundary. |
| dependency | [Exact group normal forms](Yin_C_A0105_v2.md#decision-exact-balls) | The complete rewriting system decides equality and distinctness of the actual products used in every coefficient row; no bounded unique-product conclusion is invoked. |
| dependency | [Accepted fourteen-label normality and hub identities](Yin_C_A0095_v6.md#decision-reviewed-alphabet-normality) | The six universal coefficient identities reduce each exactly-one-nonzero c/C stratum to a single type; the normality theorem supplies only the branch where both c and C coefficients are nonzero. |

### Decision reviewed-sign-strata

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:18 |
| status | proved |
| reason | Independent complete mathematical and native review verifies the zero-safe positive and negative normality theorem, all eighteen inverse-output pairs, the adjoint sign and the precise fourteen-label consequence; the mixed twelve-label face remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive and negative seven-generator supports with arbitrary zeros, exact independent-variable certificate outcomes and normality when at least one of c/C is nonzero. |
| argument | [Argument](#argument) | Whole exact coefficient calculation, inverse-pair cover, all target outcomes, direct separator, adjoint identity, v6 deductions and native reproduction boundary. |
| dependency | [Exact group normal forms](Yin_C_A0105_v2.md#decision-exact-balls) | Only actual equality and distinctness of the normalized products, without adopting a bounded unique-product conclusion. |
| dependency | [Accepted fourteen-label normality and hub identities](Yin_C_A0095_v6.md#decision-reviewed-alphabet-normality) | The six universal coefficient identities and the branch with both c/C coefficients nonzero, at precisely their accepted scopes. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0279_v1.md#whole-finding) | Complete proof, native code and README section, separate run and independent reconstruction of all rows, certificates and separators, with exact declared dependencies. |

## Current assessment

[Selected decision](#decision-reviewed-sign-strata)
