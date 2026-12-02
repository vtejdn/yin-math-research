---
author: Yin
---
# Exact Gardam word computations and bounded support tests

The [verifier](verify.py) uses Python 3.10 or later and only its standard library.
Run it with assertions enabled:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/verify.py
~~~

The command works from the repository root; an absolute path or a local invocation from this directory works as well.
The program writes no files and requires no downloaded source or root temporary script.
Its sole retained cross-J input is [J_A0004/verify.py](../Yin_J_A0004/verify.py), which supplies the appendix lists, relators and finite-quotient partition.
That file is loaded explicitly relative to this program, independently of the current working directory.
The mathematical justification is [C_A0105_v2](../../../claims/Yin_C_A0105_v2.md#statement).

The maintained implementation has completed all checks included in the default invocation:

- The 98 rules generated from the seven triangles have no conflicting left-hand sides.
  All 560 overlapping pairs among the \(14^3\) three-letter words join.
- Free substitution identifies the seven-triangle and two-generator presentations in both directions.
- Exact breadth-first balls of radii zero through eight have sizes \(1,5,17,53,161,467,1311,3637,9929\).
- The exact 32-by-28 appendix product partition equals J_A0004's 336 buckets, cell by cell.
- No nonempty row/column subrectangle without a unique product survives in the five ranges below.

| Radius pair | Pairs of maxima searched | States processed |
| --- | ---: | ---: |
| \((1,8)\) | 3,073 | 10,633 |
| \((2,7)\) | 10,011 | 107,980 |
| \((3,6)\) | 17,662 | 598,738 |
| \((4,4)\) | 6,894 | 188,790 |
| \((4,5)\) | 23,709 | 2,785,704 |

The pure partner search fixes maximal row and column indices and memoizes the required label sets separately within each such choice.
It uses no torsion or support-size filter.
The integer sorting key only determines a reproducible exploration order; it supplies no orderability hypothesis on the group.
The code returns a surviving rectangle if one exists and fails the exclusion assertion rather than reporting it as excluded.
The counts above are diagnostics of the completed exhaustive runs; soundness does not depend on their particular values.

Nesting and inversion imply unique products for every pair of subsets of \(B_r,B_s\) with \(r+s\le9\).
A single chosen pair can be tested using, for example,

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/verify.py --pair 4 4
~~~

A one-pair invocation reruns the rewriting, ball and appendix checks but does not recheck the other radius pairs.
An additional chosen pair supplies evidence only after its search completes successfully.
The largest retained slice can be reproduced separately with `--pair 4 5`; it takes substantially longer than the \((4,4)\) slice.

The triangle input is from [Gardam, Warwick slide 12](../../../literature/pdf/Gar21c.pdf#page=12).
The two-generator presentation and appendix lists are those of [Mian–Siddique, arXiv v1, pp. 2 and 10](../../../literature/pdf/MS26b--arxiv-v1.pdf).
The verifier does not run Lean or import the source authors' search programs.
The termination, confluence, presentation and search arguments are given in the linked Claim; successful execution is not an independent mathematical review.

## Separate common-character flag probe

[flag_probe.py](flag_probe.py) is a separate bounded variant; it does not change `verify.py` or extend that program's earlier ball and unique-product claims.
It imports `normal_form` and `inverse` from the existing program in this same J directory.
Its complete input consists of \(c^3,c^{-3}\), together with \([c,p]=cp c^{-1}p^{-1}\) and their inverses for \(p=a,b,d,e,f,g\).
The normalizer gives fourteen distinct nonidentity words, all in the common kernel of the type and seven-valued characters; the program checks both character conditions on every word it uses.
It checks all 91 unordered pairs of that explicit set, retaining \(u^{-1}v\) and all six primitive endpoint representatives.

Run with Python 3.10 or later and assertions enabled:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/flag_probe.py
~~~

No third-party packages or pre-existing output are needed.
The default replaceable result is `mathematics/computations/outputs/Yin_J_A0005/flag_probe.json`, derived from the program location; `--output` can select another explicit path.
The output includes the input strings, distinct normal words, every pair, six residue matrices, exact homogeneous norm coefficients and any nonzero adjoint specialization.

Arithmetic is exact in \(\mathbb F_8=\mathbb F_2[\theta]/(\theta^3+\theta+1)\) and \(\mathbb F_8[s]\).
An integer from zero through seven encodes its three constant coefficients in the basis \(1,\theta,\theta^2\).
Polynomial lists are in increasing powers of \(s\).
A nine-bit residue matrix has bit \(3i+j\) at zero-based row \(i\), column \(j\), acting on the basis \(1,\theta,\theta^2\) of \(E\) over \(\mathbb F_2\).
Positive letters contribute \(X+c_p\); negative letters contribute \(X^2+c_p^4X+c_p^6\), with the exact central normalization retained separately.
Checks include each primitive representative's reduced norm, its expected rank-one or rank-two reduction at \(s=1\), nonzero trace-zero residue, constant-field membership of all norm coefficients, finite-field inverse identities and the trace-zero condition on the adjoint matrices.

For each pair the program computes all four coefficients of the homogeneous natural determinant after one common central denominator is cleared.
It checks the original cubic condition and common-norm condition on the same pair; no finite numerical approximation substitutes for these identities.
For each pair passing the cubic condition it additionally seeks a nonzero adjoint determinant at the 36 points \(s,t\in\mathbb F_8\setminus\{0,1\}\).
These points avoid every actual word denominator.
A nonzero value certifies that the old adjoint determinant is not identically zero; zero at all 36 points would leave that question unresolved.

The completed run found 60 common-norm passes and 21 original-cubic passes.
Twenty-seven pairs had six independent projected residues, including six of the original-cubic passes.
All 21 original-cubic passes had a nonzero adjoint specialization, and none remained unresolved by that bounded specialization test.
The full residue-rank counts for ranks one through six were respectively \(1,6,12,9,36,27\).
The primitive-word cache checked 196 distinct nonidentity normal words generated by these pair calculations.

Thus the residue test is nonvacuous on actual common-character inputs passing the original cubic, but this run demonstrates no support exclusion beyond the existing adjoint-determinant test.
Dependent first residues are not a sufficient chain certificate: the pair `ACB`, `cab` passes the cubic, has residue rank five, and has nonzero adjoint determinant at \(s=t=\theta\).
The unbounded word problem, all longer supports, and a complete characterization of degree-one chains remain outside this finite run.
The pole/flag argument and a hand-checkable independent-residue example are retained in [the fixed pole and residue argument](../../../claims/Yin_C_A0110_v8.md#argument).

## Separate five-label normality probe

[normality_probe.py](normality_probe.py) tests only the fixed support \(S=\{a,a^{-1},b,b^{-1},b^2\}\), whose seven-letter normal forms are `a,A,b,B,F`.
It reuses the same exact normalizer and changes neither `verify.py` nor `flag_probe.py` or their prior scopes.
The coefficient variables \(z_i,w_i\) are independent while constructing polynomial identities; the intended complex specialization is \(w_i=\overline{z_i}\), with all five \(z_i\ne0\).
The tested expressions are \(H=[D_z,D_w^\dagger]\) and \(E=\operatorname{ad}_{D_z}^3(D_w^\dagger)\), as in [C95 v2](../../../claims/Yin_C_A0095_v2.md#a-finite-certificate-without-characters).

Run with Python 3.10 or later and assertions enabled:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/normality_probe.py
~~~

No third-party packages or pre-existing output are required.
The default replaceable output is `mathematics/computations/outputs/Yin_J_A0005/normality_probe.json`, derived from the program location; an explicit `--output` is also supported.
This output retains the exact 175-column \((3,1)\) monomial basis, the 25-column \((1,1)\) basis, every nonzero integer row of \(E,H\), the actual group normalizations used, and the selected certificate with all occurrences at its output word.
Indices in the output are zero-based, in the label order `a,A,b,B,bb`.
An \(E\)-basis element is encoded by its five \(z\)-exponents and the index of its single \(w\)-factor.
Arithmetic is over the integers throughout; no finite characteristic or floating-point threshold is used.

The completed run collected 2500 expanded \(E\)-occurrences into 326 nonzero group rows, and fifty \(H\)-occurrences into sixteen nonzero rows.
It found 126 nonzero monomial \(E\)-rows.
The first selected certificate is the row at `D`, meaning the group element \(d^{-1}\), with exact coefficient
\[
                  E_{d^{-1}}=z_{a^{-1}}^2z_{b^2}w_b.
\]
All three occurrences at this output have the literal word `bbAAB`; the two other contributions have coefficients \(3\) and \(-3\) on the same second monomial and cancel.
The identification `bbAAB = D` also follows from \(d=ba^2b^{-2}\).

The program independently reconstructs all polynomial rows by three successive sparse commutators, normalizing intermediate products, and checks equality with the collected four-term binomial expansion.
It also reconstructs the selected row from all its contributing occurrences and from the recursive result.
These are implementation self-checks, not an independent mathematical review.

After the genuine-adjoint specialization this coefficient is \(c_{a^{-1}}^2c_{b^2}\overline{c_b}\ne0\) for every coefficient vector of the specified full support.
Hence no such element satisfies the triple relation at all: the normality implication on this full support is vacuous.
The calculation stopped at this certificate, as assigned.
Quadratic multiplier row-space tests, proper support faces, real-adjoint or Groebner solving, and enlarged supports were not run.
The result excludes this fixed full-support normality candidate; it neither proves the domain conjecture nor excludes arbitrary finite annihilators of every element on these labels.
The exact result and its scope are retained in [the fixed five-term coefficient identity](../../../claims/Yin_C_A0095_v3.md#argument).

## Separate symmetric six-label normality probe

[normality_symmetric_probe.py](normality_symmetric_probe.py) tests exactly \(S=\{a,a^{-1},b,b^{-1},b^2,b^{-2}\}\), with normal labels \(a,A,b,B,F,f\), using the existing J5 normalizer.
Run with assertions enabled:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/normality_symmetric_probe.py
~~~

Python 3.10 or later and its standard library suffice.
The default replaceable output is `mathematics/computations/outputs/Yin_J_A0005/normality_symmetric_probe.json`, derived from the program location; `--output` is supported.
The prior five-label and flag programs and their completed scopes are unchanged.

The output retains the 336-column \((3,1)\) and 36-column \((1,1)\) bases, all collected \(E,H\) integer rows, actual group normalizations, rational echelon rows expressed in original \(E\) rows, and every quadratic-multiplier test.
Label and column indices are zero-based; fractions are encoded as `[index,numerator,denominator]`.
The four-term expansion and three recursive commutators agree exactly.
The full-support selfadjoint control with real coefficients \((1,1,2,2,3,3)\) makes every \(E,H\) row zero, and no nonzero monomial \(E\) row occurs.

The completed calculation collects 5184 \(E\) occurrences and 72 \(H\) occurrences into 368 and sixteen nonzero group rows.
The \(E\) row space has rational rank 112 in 336 columns.
All 21 degree-two \(z\) multipliers are tested for each of the sixteen \(H\) coefficients: 160 memberships and 176 nonmembers among 336 tests.
Every \(H\) coefficient has a successful multiplier, so the C95 v2 sufficient certificate proves normality for every genuine complex full-support solution of the triple relation on this exact six-label support.
The premise is nonempty by the selfadjoint control.

Every successful combination was reconstructed from the original \(E\) integer rows.
Each failed membership has a rational functional verified to annihilate all \(E\) rows and pair nontrivially with its target.
Individual failed multipliers do not invalidate the sufficient criterion when another multiplier works, and these linear functionals are not genuine-adjoint coefficient solutions.
These are development self-checks, not independent review.
Proper coefficient faces, nonlinear or Groebner solving and enlarged supports were not tested.
The complete mathematical certificate table is in [the fixed six-term argument](../../../claims/Yin_C_A0095_v4.md#sixteen-exact-linear-certificates).
This result neither proves the general domain conjecture nor excludes arbitrary finite annihilators of every element on this support.

### Deduction for all coefficient subsets

The unchanged original rows also support [the two-square theorem](../../../claims/Yin_C_A0095_v5.md#statement).
It selects sixteen exact square-multiplier identities for the eight opposite coefficient pairs and uses both unstarred variables in each pair.
This proves commutation from the third commutator for two arbitrary, independently chosen elements of the six-dimensional complex span, allowing all zero coefficients.
The normality consequence therefore covers every coefficient subset.
This is a further algebraic deduction from the existing rows, not a proper-face search or a change to the native computation.
The complete additional identities and zero-coefficient cases are retained in [the fixed argument](../../../claims/Yin_C_A0095_v5.md#argument).

## Complete triangle-generator alphabet

[generator_alphabet_probe.py](generator_alphabet_probe.py) uses the fourteen distinct labels in `abcdefgABCDEFG` order, with independent coefficient vectors.
It imports the unchanged normalizer and the six-label row constructors for its exact specialization control.
Run with assertions enabled:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/generator_alphabet_probe.py
~~~

Python 3.10 or later and its standard library suffice.
The default replaceable output is `mathematics/computations/outputs/Yin_J_A0005/generator_alphabet_probe.json`; `--output` accepts another explicit path.
It contains the 7840-column triple-commutator and 196-column self-commutator bases, all original integer rows, actual normalizations, exact controls, complete or partial echelon data and every selected target status with its evidence.
The coefficient construction collects 153664 and 392 raw occurrences into 3564 and 98 nonzero rows, respectively.
Direct and recursive expansions agree; the full-support selfadjoint control and complete six-label specialization agree exactly as well.

Only squares of unstarred variables occurring in each self-commutator coefficient are tested.
All 288 selected targets completed in the recorded run: 66 memberships and 222 exact nonmemberships, with no unresolved target.
The rational row rank is 3040; eighteen self-commutator rows have all required squares, 48 have at least one, and fifty have none of the selected squares.
Sixty memberships have a single original-row certificate, and six were supplied by full sparse rational elimination.
Each successful combination is reconstructed from original integer rows, and each nonmember has a functional checked to annihilate every original row and to pair nontrivially with its target.
These functionals are not coefficient evaluations or nonnormal solutions.

The first certificate phase is capped at 120 seconds and 500000 stored nonzero entries, including combinations.
The recorded run completed that phase in approximately 82.02 seconds with conservative nonzero accounting reaching 307287.
A later resource stop records unfinished targets and never manufactures nonmembership; run times are machine-dependent.
The fixed native computation, explicit identities and generated evidence support the [complete bounded argument](../../../claims/Yin_C_A0095_v6.md#complete-square-certificate-computation).
No other quadratic multiplier family, nonlinear solver, Groebner calculation or enlarged support is part of this program.

Six successful original-row identities also feed the separate [genuine-adjoint normality theorem](../../../claims/Yin_C_A0095_v6.md#statement).
It needs only the coefficients at c and its inverse C to be nonzero; the other twelve may vanish.
The theorem combines those identities with the actual type grading and trace positivity, rather than asserting the missing independent-variable row-space memberships.
The native implementation self-checks are separate from mathematical independent review, whose exact scope belongs to the selected fixed Claim finding.

## Positive and negative seven-generator strata

The program `positive_alphabet_probe.py` fixes the literal positive alphabet `abcdefg`.
It constructs the coefficients of \(H=[D_z,Y_w]\) and \(\mathcal E=\operatorname{ad}_{D_z}^3(Y_w)\), where \(D_z=\sum_p z_pp\) and \(Y_w=\sum_p w_pp^{-1}\), first with independent complex coefficient variables.

Run it with assertions enabled:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/positive_alphabet_probe.py
~~~

Python 3.10 or later and the standard library suffice.
The program uses the unchanged J5 normalizer and exact rational linear-algebra helpers in `generator_alphabet_probe.py`.
Its separate replaceable output is `mathematics/computations/outputs/Yin_J_A0005/positive_alphabet_probe.json`; `--output` accepts another explicit path.
It retains both bases, every original integer coefficient row, actual group normalizations, all target certificates or separating functionals, the complete rational echelon basis and the inverse-pair cover.
Sparse rational entries are `[index,numerator,denominator]`, with zero-based indices.
Programs and outputs belonging to earlier tests are unchanged.

The bidegree-\((3,1)\) basis has 588 columns, and the bidegree-\((1,1)\) basis has 49.
There are 9604 raw triple-commutator occurrences and 98 raw self-commutator occurrences, collected into 869 and 36 nonzero rows.
Direct and recursive constructions agree exactly.
The all-ones positive coefficient vector gives a full-support normal control, checked on the actual rows.
No nonzero triple-commutator coefficient is a single monomial.

The exact rational row rank is 513.
All 72 selected square targets completed: 60 memberships and 12 exact nonmemberships, with no unresolved targets.
Thirty self-commutator rows have both required squares; six have neither.
Every membership is reconstructed as a rational combination of the original integer rows.
Each nonmember has a rational functional checked against all 869 original rows and paired nontrivially with its target.
These nonmemberships are statements about the specified linear certificate test, not nonnormal coefficient assignments.

For the genuine-adjoint specialization \(w=\overline z\), eighteen covered rows and their inverse outputs cover all 36 nonzero self-commutator coefficients.
The program verifies the formal coefficient transpose relation at every inverse pair and retains the complete cover in `genuine_adjoint_inverse_pair_cover`.
Each chosen coefficient has certificates for the squares of both unstarred variables occurring in it.
If either variable is nonzero, its certificate forces that coefficient to vanish; if both are zero, its displayed polynomial already vanishes.
The inverse coefficient is its complex conjugate under the genuine adjoint.
This proves the candidate normality statement for all complex positive-generator coefficients, including zeros, without asserting the twelve missing independent-variable identities.
The [complete candidate argument](../../../claims/Yin_C_A0095_v7.md#argument) retains the eighteen-pair table, all twelve failures, a direct separating functional, the exact adjoint sign proving the negative-generator case, and the precise use of accepted C95 v6 for the c/C consequence.
The remaining mixed twelve-label face with both c and C coefficients zero is not settled.

A separate full-alphabet specialization control requires `mathematics/computations/outputs/Yin_J_A0005/generator_alphabet_probe.json`, produced by the frozen `generator_alphabet_probe.py`.
An alternative full-alphabet output path can be supplied with `--full-control-output`.
To reproduce that control from native inputs, first run:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/generator_alphabet_probe.py
~~~

Then run the positive program above.
The full-alphabet integer rows are the required input to this comparison; the positive program does not silently regenerate that older output.
They were available in the recorded run, and the entire positive-variable specialization agreed exactly.
When that input is absent, the positive program records the comparison as `not_available`; its own direct and recursive integer constructions and square tests still run.
Such a run does not reproduce the unavailable cross-control.

The first certificate phase is capped at 120 seconds and 500000 stored nonzero entries, including certificate combinations.
The recorded run processed all 869 rows and all 72 targets in about 0.79 seconds, with conservative nonzero accounting of 19328 and no cap reached.
A resource stop is recorded as unfinished rather than as nonmembership.
No nonlinear solver, Groebner calculation, enlarged alphabet or further coefficient-face search belongs to this program.
Native reconstruction checks remain distinct from independent review of the fixed candidate.

## Mixed twelve-generator face

The program `mixed_twelve_probe.py` fixes the literal inverse-closed alphabet `abdefgABDEFG`, omitting c and C from both independent coefficient vectors.
It constructs all integer coefficients of the self-commutator and triple commutator in the actual group, using the unchanged exact normalizer and rational helpers in this J.
The [full argument](../../../claims/Yin_C_A0095_v8.md#argument) records the zero-safe combined inverse-pair criterion and the six residual coefficient identities.

Run with assertions enabled:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/mixed_twelve_probe.py
~~~

Python 3.10 or later and the standard library suffice.
The native path determines the default replaceable output `mathematics/computations/outputs/Yin_J_A0005/mixed_twelve_probe.json`; `--output` accepts an explicit alternative.
The output retains both original integer arrays, bases, actual group normalizations, all target certificates or separating functionals, complete rational echelon data, both inverse-pair covers, the residual array and its raw contribution records.
Sparse rational entries are `[index,numerator,denominator]`, with zero-based indices.

The 82944 triple occurrences give 3096 nonzero rows on 4368 columns; the 288 self-commutator occurrences give 80 nonzero rows on 144 columns.
Direct and recursive constructions agree, and the all-ones vector gives a full-support selfadjoint control.
The exact rational row rank is 2326.
All 192 appearing-variable square targets complete: 150 members, 42 exact nonmembers and no unfinished targets.
Every membership is reconstructed from original rows and every nonmembership has an annihilating functional checked against all original rows.
No failed square test is interpreted as a nonnormal coefficient assignment.

Thirty inverse pairs have a complete square family on one side.
Nine more are covered by combining successful variables at both outputs and checking that their union meets every quadratic monomial through its unstarred or conjugate factor.
Under the genuine adjoint this leaves only the two output words C and c.
The direct residual second commutator has 864 raw occurrences and 442 nonzero rows on 156 columns, agrees with its recursive construction, and is checked after substitution against the original two retained rows.
Six actual output words each have exactly one raw contributor; their coefficients force the six positive coefficients to vanish if the C coefficient were nonzero, contradicting its original polynomial.
The exact six rows and contributor lists remain in `residual_second_commutator`.
This supports the candidate mixed-face theorem, whose use of genuine-adjoint conjugacy does not establish an independent-second-vector theorem.

The optional full-alphabet cross-control uses the frozen `generator_alphabet_probe.json`, produced by running `generator_alphabet_probe.py` first, or an explicit `--full-control-output` file.
It compares every integer coefficient after restricting both vectors to the twelve stated labels.
That control was available and passed in the retained run.
If the required output is absent, the program records `not_available`; the independent direct and recursive constructions still run and no unavailable cross-control is claimed.
The previous complete-alphabet section gives the prerequisite command, and the mixed program does not silently rerun it.

The first certificate phase is capped at 120 seconds and 500000 accounted stored nonzero entries, including certificate combinations and residual evidence.
The retained run completed in about 8.18 seconds for that phase, with high water 127460 and no stop condition reached.
The residual calculation is a fixed extraction from this same input, without an enlarged support, nonlinear solver or Groebner search.
Resource stops remain unfinished results.
Native reconstruction and development readback are distinct from independent review of the complete fixed proof.


## Cyclic Laurent two-transverse separation

The separate native program [cyclic_laurent_probe.py](cyclic_laurent_probe.py) supplies the exact finite certificate for the cyclic two-transverse comparison fixed in [Yin_C_A0374_v1](../../../claims/Yin_C_A0374_v1.md#argument).
It does not alter the previous native probes.
Its field is GF(64)=GF(8)[omega]/(omega^2+omega+1), with GF(8)=F2[theta]/(theta^3+theta+1).
The default invocation is:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/cyclic_laurent_probe.py
~~~

Python 3.10 or later and the standard library suffice.
The default replaceable output is `mathematics/computations/outputs/Yin_J_A0005/cyclic_laurent_probe.json`, located relative to this native J; `--output` permits an explicit alternative.
The first run is bounded by 120 seconds, jet order two, 36 positive endpoint pairs and 12 exponent residue classes.
The output retains the full 432 arrays of off-diagonal jets at the three cyclic zero places, including exact valuations zero through two and an explicit lower-bound marker for higher valuations.
The all-exponent interpretation needs the proof that these jets depend only on n modulo 12 for n at least three, together with the norm and diagonal-valuation inequalities; it is not inferred by sampling large exponents.

The completed development run excludes every cyclic target.
Of the 360 transverse records, 342 have all three category valuations visible; norm compatibility leaves only three n=3 candidates, all excluded by the unchanged exact normalizer in `verify.py`.
The other 18 records have an invisible central valuation but visible side valuations summing to one; the diagonal inequality bounds n by at most two without assuming a bound on the invisible valuation.
This handles the possible high-order Frobenius cancellation in that category.
The 108 n=0,1,2 base cases use the proved finite target-exponent bounds and retain every normal-form comparison; exactly 18, 9 and 6 endpoint pairs respectively meet the target union.
The completed run took about 0.75 seconds.
These are exact development calculations, not an independent review or a normality theorem for the larger Laurent family.


## First three-transverse cyclic return

The separate [cyclic_three_transverse_probe.py](cyclic_three_transverse_probe.py) supplies exact jets and the exhaustive finite exceptions for the actual word equation `b c^n a^2 = c^i a c^j`, as derived in [C374 v2](../../../claims/Yin_C_A0374_v2.md#argument).
It imports the pure GF64 arithmetic/jet helpers from the unchanged `cyclic_laurent_probe.py` and the unchanged actual-word normalizer `verify.py` in this J.
No previous native file is modified.

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/cyclic_three_transverse_probe.py
~~~

The standard-library program resolves its default replaceable output to `mathematics/computations/outputs/Yin_J_A0005/cyclic_three_transverse_probe.json` using the containing J name; `--output` permits an explicit alternative.
It uses order-two jets, twelve positive and four negative exponent residue representatives, the five finite exponents from -2 through 2, and a default 120-second cooperative cap.
The positive all-exponent reduction uses the proved modulo-12 jet dependence for n at least three.
Negative n=-m is separately normalized by multiplication by `(1+s)^m`, changing the norm count to `3H+i+j=2m+2`; its all-m leading-order proof is recorded in the responsible argument.
The finite remaining target-exponent bounds are derived from polynomial-entry valuations before enumeration.
Every jet coefficient and every candidate target normal form is retained.

The development run completed in about 0.045 seconds.
Its positive category valuation sums are at most two, excluding every positive n at least three by the norm count.
Its negative categories are exactly `(1,2,0)` for the retained checks, with the separate proof covering all m at least three.
Among the five finite cases there is exactly one match: `(n,i,j)=(0,-1,0)`, agreeing with the actual triangle relation `ba=c^{-1}`.
This is one three-transverse word family, not a classification of all such families and not a normality theorem for an arbitrary Laurent input.
The run and its internal assertions are development evidence, separate from independent proof and native review.


## Complete three-transverse setup and bounded first return pass

The separate [cyclic_e3_return_probe.py](cyclic_e3_return_probe.py) treats the canonical positive shapes `p c^N q c^m r`, with p,q,r in `abdefg`, m in {0,1,2}, and all integer N through the fixed [C374 v3 argument](../../../claims/Yin_C_A0374_v3.md#argument).
The signed-letter conversion retains the external cyclic factors and the shift of N.
The literal 33-entry right-block table is the accepted C374 table, checked by the unchanged exact normalizer; it is not reconstructed from a sampled exponent search.
Pure GF64 operations are imported from the unchanged `cyclic_laurent_probe.py`, and `verify.py` supplies the unchanged original-group normal forms.

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/cyclic_e3_return_probe.py
~~~

The standard-library program resolves its replaceable output to `mathematics/computations/outputs/<actual J name>/cyclic_e3_return_probe.json`; `--output` accepts an explicit alternative.
The fixed first pass uses order-two jets, 450 remaining shapes, twelve positive and four negative residue classes per shape, and a default 120-second cooperative time cap.
The proof of the positive modulo-12 and negative modulo-4 dependence, the separate central normalization for negative exponents, and every norm/diagonal bound precede the finite tests in the responsible argument.
An invisible valuation is only a lower bound of three.
The program retains unresolved classes and never treats failure to see a leading coefficient as an exclusion.

The accepted table completely handles 198 of the 648 shapes, including 36 all-integer return families from cyclic right blocks.
For the other 450 shapes the completed development pass retains 7200 jet records and 2256 exhaustive finite exponent checks, with every candidate target range supplied by the proved valuation bounds.
It finds 150 actual finite returns and leaves 387 unbounded residue classes unresolved (243 positive, 144 negative) on 168 shapes.
Every unresolved record includes its actual shape, parameter residue and lower bound, and necessary target coordinates as affine functions of that one parameter.
No cyclic-target class remains unresolved in this pass.
This first pass alone classifies 480 shapes; the exact resolver below completes the other 168.

The output status `complete_bounded_pass` describes completion of this finite work range, not a full classification of E3 or a normality theorem.
The `unresolved` array is part of the mathematical result and must not be omitted when using the output.
The completed run took about 5.45 seconds; a resource stop instead preserves its partial records and unfinished scope.
The [complete verified scope](../../../audits/reviews/Yin_R_A0295_v1.md#verified-scope) and [independent bound-repair review](../../../audits/reviews/Yin_R_A0296_v1.md#targeted-repair-finding) together inspect the current all-parameter proof and native evidence.


## Exact rational-entry resolution of the E3 affine classes

The separate [cyclic_e3_exact_entry_resolution.py](cyclic_e3_exact_entry_resolution.py) closes the 387 affine classes retained by the preceding bounded pass, using the ordered matrix reductions and exact rational-function valuations in [C374 v3](../../../claims/Yin_C_A0374_v3.md#fixed-entry-equations-for-every-affine-class).
It uses the preserved `cyclic_e3_return_probe.json` as an explicit required generated input; it does not silently regenerate it or search for alternatives.
From empty outputs, run the prerequisite and then the resolver:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/cyclic_e3_return_probe.py
python -B mathematics/computations/programs/Yin_J_A0005/cyclic_e3_exact_entry_resolution.py
~~~

Both programs use Python 3.10 or later and the standard library.
The resolver derives its default input/output directory from its actual containing J name and writes the separate replaceable `cyclic_e3_exact_entry_resolution.json`; `--input` and `--output` accept explicit paths.
Its cooperative time limit is 120 seconds.
Both stages calculate the parameter lower bound from the hidden category valuation, including its central order, while preserving the separately recorded target coordinates.

The new arithmetic uses full polynomials over GF64, exact adjugates, and repeated exact division at a cyclic linear factor; it does not increase jet order or test a larger exponent sample.
All fixed letter/right-block adjugate identities are checked.
A selected entry gives at most one integer parameter for each nonconstant-factor branch.
The positive-right diagonal branch is checked for exact off-diagonal zero and, if present, would compare all nine rational entries to decide the entire parameter family; none of the 90 actual positive-right classes has diagonal B.
Every admissible finite parameter is tested by the actual group normalizer.

The complete development run excludes 366 classes by the necessary parameter's range/residue, 18 by an identically zero fixed target entry, and three by unequal actual normal forms.
There are no new finite returns or new infinite families.
The resolver verifies all 7200 first-pass class keys, recorded jet-derived decisions and affine coordinates, reconstructs the exact set of 2256 required finite checks, and reruns every stored word comparison in them.
The accepted-table finite controls are also checked.
This reconciliation does not substitute developer checks for independent proof review of the complete result.

The complete canonical classification has 36 all-integer families, 285 shapes with 312 finite returns, and 327 shapes with no returns, covering all 648 shapes.
All finite target coordinates and infinite affine formulas are retained.
Signed conversion yields 216 all-integer families, 888 signed triples with 996 finite returns, and 624 triples without returns, covering all 1728 signed triples.
Every finite signed substitution is rechecked in the actual group.
The completed resolver run took about 0.235 seconds.
The status `complete_exact_resolution` concerns the support-return classification, not coefficient cancellation, independence of commutator terms, a Laurent-family normality theorem, or completion of A0002.

## Independent complete return check

The retained [verify_complete_returns_independent.py](verify_complete_returns_independent.py) imports no author calculation program or field/word helper.
It independently reconstructs field arithmetic, all 7200 polynomial jets, 2256 finite target checks, 387 rational-entry exclusions, the actual triangle normalizer and complete canonical/signed tables.
Run the preceding two commands before:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/verify_complete_returns_independent.py
~~~

The checker uses Python 3.10 or later, the standard library, assertions enabled, and a default 120-second cooperative limit.
Its actual-J-relative default output is `complete_returns_independent_review.json`; `--probe`, `--resolution`, `--output` and `--seconds` select explicit alternatives.
Inspect the status and the separate `lower_bound_discrepancies` array, not only the process exit code.
The corrected inputs give `complete_independent_finite_check` with no discrepancies.
[R295](../../../audits/reviews/Yin_R_A0295_v1.md#native-lower-bound-finding) retains the original 42-record discrepancy and its scope; [R296](../../../audits/reviews/Yin_R_A0296_v1.md#targeted-repair-finding) separately verifies the repair and reconnects it to the whole argument.
The checker is retained finite evidence, not a formal proof system or a substitute for the all-parameter mathematical review.

## Exact projected degree bounds

The retained [cyclic_projected_degree_bounds.py](cyclic_projected_degree_bounds.py) supplies the exact finite support evidence for the complete Laurent-family theorem [C95 v10](../../../claims/Yin_C_A0095_v10.md#decision-reviewed-full-laurent-family).
It uses the accepted complete signed output of `cyclic_e3_exact_entry_resolution.py`, the C374 two-factor table, the complete actual-group normalizer, and the proved C95 v9 four-factor target box \([-7,7]^2\).
It does not enlarge a word ball or use finite exponent samples as an all-integer argument.
From empty outputs, run the two E3 prerequisite commands above before:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/cyclic_projected_degree_bounds.py
~~~

The program uses Python 3.10 or later and the standard library, with assertions enabled and a default cooperative limit of 120 seconds.
Its actual containing J name determines the default output directory; `--input` and `--output` accept explicit paths.
The separate replaceable output is `cyclic_projected_degree_bounds.json`.
It contains all 144 signed two-factor returns, both placements of the 996 finite three-factor returns and 216 infinite families, the 690 fixed-triple returns, every returning four-letter input and every nonzero projected E4 coefficient row.
For the second three-factor placement the inverse representative's left and right cyclic shifts are retained.
The program checks every finite opposite-placement substitution in the actual group.

All \(12^4=20736\) four-letter inputs are compared with the exhaustive theorem-backed set of \(6\cdot15^2\) single-transverse targets.
There are 4632 returning input words.
The complete E4 expansion has 82944 raw occurrences, of which 18528 project to these components; collecting commuting coefficient monomials leaves 186 nonzero rows and 4878 nonzero integer entries.
All projected rows and coefficients match the accepted mixed-face direct expansion.
For \(t\in\{a,f,g\}\) choose the left coordinate, and for \(t\in\{b,d,e\}\) choose the right coordinate.
The exact fixed two-, three- and four-letter extrema in that coordinate are respectively \([-1,1]\), \([-2,2]\), and \([-3,3]\) in every component.
All internal two-factor returns have selected coordinate of absolute value at most two.
All finite three-factor entries have absolute value at most three; every infinite family has selected coordinate zero or \(n+\beta\), with \(|\beta|\le1\).
These are complete support and coefficient checks, not independent review of the new normality proof.
The [independent whole-proof review](../../../audits/reviews/Yin_R_A0298_v1.md#whole-finding) separately reconstructs all four-letter returns and the full coefficient array, and checks both degree comparisons and every declared input.


## Characteristic-polynomial height diagnostic

The separate [characteristic_height_probe.py](characteristic_height_probe.py) computes exact characteristic-polynomial heights for the actual Gardam adjoint representation on the nine-dimensional central division algebra.
It reuses the GF(8) arithmetic and actual letter parameters in `flag_probe.py` and the complete actual normalizer in `verify.py`; neither existing program is modified.
The basis is \(\theta^iX^j\), ordered first by j and then i, with \(0\le i,j<3\).
Integers encode polynomials in s by binary coefficient bits, and each rational coefficient is retained as a reduced numerator/denominator pair.
For a letter with parameter c the program applies \(X+c\) on the left and \(X^2+c^4X+c^6\) on the right, dividing by s+1; the inverse reverses the two factors.
It verifies both products of these factors and both inverse adjoint products.
The characteristic determinant uses subset expansion over \(\mathbb F_2[s,T]\), where all permutation signs are one, and does not divide by integers in characteristic two.

Run from the repository root with Python 3.10 or later, the standard library and assertions enabled:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/characteristic_height_probe.py --seconds 120
~~~

No earlier generated output is required.
The cooperative cap is at most 120 seconds.
The actual containing J directory selects the default output at `characteristic_height_probe.json` in that J's replaceable output home; `--output` may select another explicit path.
Only a complete successful calculation is published.
The output retains the exact adjoint numerator matrices and denominators, actual normal forms, complete characteristic coefficients, primitive projective coordinates and heights.

The fixed inputs are c, bca, cc and acA, where uppercase means inverse.
They give heights 2, 6, 4 and 2, respectively.
The inverse-c control has the same characteristic polynomial as c, and the actual conjugacy control acA has that polynomial as well.
The exact ratio H(bca)/H(c)=3 supplies one further candidate ccc; its entire characteristic polynomial equals that of bca.
The direct C2 character with values (0,1,1,1,1,0,0) on (a,b,c,d,e,f,g) checks all seven relators and excludes conjugacy of bca with both ccc and its inverse.
No word ball or search over candidate groups is performed.

The [fixed height theorem](../../../claims/Yin_C_A0386_v1.md#exact-power-formula) proves the all-integer formula independently of this finite diagnostic.
Actual adjoint characteristic polynomials are invariant under inversion, so spectral comparison cannot choose between the two remaining signs.
These computations are development checks, not independent review or a complete algorithm for group conjugacy.

The fixed native and every characteristic coefficient in C386 were independently inspected in [R321](../../../audits/reviews/Yin_R_A0321_v1.md#whole-height-finding).
The separate [reviewer-owned checker](verify_characteristic_height_independent.py) uses a GF(64) split model, an independent determinant calculation and explicit degree bounds for the same six fixed records.
Its exact reproduction commands and observed scope are retained in [the supplementary finding](../../../audits/reviews/Yin_R_A0321_v1.md#supplementary-native-verification); that instrument is honestly recorded as self-reviewed, separately from the independent C386 finding.
