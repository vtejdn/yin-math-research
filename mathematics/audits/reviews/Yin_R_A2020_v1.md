---
author: Yin
---
# Primitive closed walks and simultaneous translations at fixed width

## Finding

At 2026-12-27T08:35 UTC I found the full statement and argument of [C2053 v1 as submitted at 08:32 UTC](../../claims/Yin_C_A2053_v1.md#decision-initial) correct under their stated hypotheses.
I reviewed the fixed text for Yin as an isolated agent with no role in proof development.
I formed my findings from the submission, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the pertinent mathematical passages, without development discussions, drafts, defenses or prior verdicts on C2053.
I then checked the selected decisions and review coverage of the direct dependencies.
The tests for the specified arithmetic input are necessary under (9).
They leave the existence of a transfer and both general torsion-free questions open.

### The two traces and the proper powers

All deficits in either doubled graph are even and have the same total on both sides.
Pairing the deficits preserves the signed matrix, as do the diagonal pairs.
In the unpadded scalar case at most two labels would make \(H\) cyclic, so in every case \(2\le q=O_K(1)\).
The specialization to the actual labels keeps the auxiliary factor fixed, even when the original identity has its own free generator.
Thus the free identity test implies the actual one on the same marked walks.

On directed edges \(J\) transports from the given edge to its reverse with the sign, and \(DD^*-I\) then excludes exactly that reverse while allowing parallel edges.
Taking the trace enforces this exclusion also at the join.
Since \(J^2=I\) and its odd traces vanish, the first trace logarithm contributes \(kd\log(1-z^2)\).
Moving the remaining rectangular factors by cyclicity gives the vertex polynomial divided by \(1-z^2\), subtracting \(2k\log(1-z^2)\).
Multiplication of the coefficient at \(z^{2l}\) by \(-2l/(2k)\) gives the constant \(d-2=q-1\) and the factor \(2q^l\) on the normalized Chebyshev trace in (5).
Cyclicity identifies the normalized even moments of both vertex blocks with those of \(c|Y|\), also at degree zero.
This proves the exact comparison before removing repetitions.
The geometric average giving \(f_R\) is bounded in squared modulus by \(\min(1,(Rx)^{-2})\) for \(0<x\le1\).
Integrating after the substitution in (1) costs \(O_K(R^{-1})\) both within \(1/R\) of \(\pi/2\) and on its complement, as required in (2).

For the unsigned adjacency the free tree estimate gives \(\|I+a+b\|^2\le9-(4-2\sqrt3)\).
Adding the remaining block of norm at most \(d-6\) to twice this operator leaves a uniform gap from \(d\).
In the other two graphs each squared displacement by a generator in \(S^{-1}S\) is at most \(2d^2u b_0\).
For \(r=\lfloor(2d\sqrt{2u})^{-1}\rfloor\) the trace pairing with the projection gives modulus at least \(b_0/2\) on the whole ball.
Parseval gives \(|B_r|b_0\le4\).
The cyclic subgroup used in the proof is infinite of infinite index, so the shorter coset representatives and their distinct right multiples give
\(|B_r|\ge(1+\lfloor r/2\rfloor)^2\gtrsim_K u^{-1}\), including the bounded-radius range after adjusting the constant.
In the padded case the quadratic form comparison with weight \(\gamma=2|S|/d\) bounds the normalized low trace by the scalar trace through \(u/\gamma\).
Indeed an excess would force a nonzero intersection with the scalar high spectral space, contradicting the comparison.

The resulting \(O_K(u)\) mass bound at the two ends yields an exponential integral \(O_K(1/j)\).
The hyperbolic cosine estimate follows from \(2(d-|x|)/d\ge1-x^2/d^2\) and the derivative lower bound in the argument.
Hence (5) gives (6), since the extra \(O_K(q^j)\) is absorbed.
A period of a repeated directed sequence closes at its initial type and has even length.
Its label has a power equal to the identity, so torsion-freeness of the actual product group makes the period an identity walk.
With its start marked it determines the repetition, and the geometric sum in (7) costs \(O_{k,K}(1/j)\) per half-period.
This proves (3), including \(R=1\) with empty sums.

### The logarithm and the free comparison

For \(x>0\) the dyadic sequence \(f_{2^n}(x)\) decreases to zero on the scaled spectrum.
Summing its nonnegative successive differences with weights \(n+1\) counts each tail once, giving \(\sum_n f_{2^n}(x)\).
The quadratic errors before \(2^nx=1\) and inverse squares afterwards have bounded sums, leaving \(\log_2(1/x)+O(1)\).
At zero all differences vanish.
Integration therefore gives the stated main term \(-\mathcal P_G(Y)/(k\log 2)\) with a scaling correction bounded by \(\log_2(d/c)\), including the zero matrix.
For the free comparison the finite permutations detect every prescribed nonempty reduced word by following its suffixes from the identity.
Their image group's regular action supplies the finite models for C451.
Its integral Gram product and upper semicontinuous truncated logarithm give \(\mathcal P(Y^\circ)\ge0\), also for singular matrices.
In each finite partial sum the absolute differences in (4) consequently cost at most a bounded free contribution and the summable errors \(O_{k,K}((n+1)^2 2^{-n})\) in either direction.
Taking increasing limits proves the extended inequalities.
The sufficient estimate gives a summand \(O_{K,A,\delta}((n+1)^{-1-\delta})\) by (2).

For injective \(Y\) the ordinary evaluation attains rank \(k\) in a tracial extension of the scalars.
The upper bound and free Haar equality in C976 then force rank \(k\) in the free group.
Every support word there is a positive letter, so C1740 (2) applies with rank \(k\) and length one.
Its constant is uniform here by finiteness of the integral coefficient lists up to relabeling.
The dyadic intervals above \(1/R\) contribute at most a constant times \(R^{-1/k}\sum_{j\ge0}2^{j(1/k-2)}\), proving (8).
I checked the condition on block counts in [R1700](Yin_R_A1700_v1.md#finding) against the [adopted counts](../../claims/Yin_C_A1739_v1.md#decision-reviewed-word-index) and [R1699](Yin_R_A1699_v1.md#finding).
In this application the pencil already has size \(k\), so even counting every strict diagonal block gives at most \(k\).

### The arithmetic scales

For the optional divisibility hypothesis each collected entry uses at most \(K\) translations per input row with multiplicity.
The support, common denominators and unsigned bounds in C2006 apply before cancellation.
Its estimate (12) gives \(\exp(-m\ell+o(L))\) as an upper bound on the norm of every nonzero entry.
Since \(m\ell=\theta L/2+o(L)\) and \(kD\) is polynomially bounded, this gives (9) for the asserted range of \(a_0\).
The subsequent proof needs only (9).

In C2023 the geometric tail after a fixed number of stages and the row count concern \(V\) itself.
The factor \(\log P(1+l_g)\) is absorbed by \(P^{10^{-9}-\beta}\) since \(l_g=O(P^{5\cdot10^{-11}})\).
The separate \(a-1\) entries give the corner lower bound and trace \(2D/3\), hence a contraction on the right of \(V\).
Distinct coordinate and coset pairs make \(W\) isometric.
Applying (9) to the full array before discarding the tail costs \(e^{-a_0L/2}\) off \(Q\), with a further \(e^{-P}\) error in norm on discarding the tail.
Both errors times \(\sqrt D\) tend to zero.
Each retained diagonal of \(W^*QW\) contributes at most \(k\) times the normalized mass by right translation.
Division by \(k|I|\) gives the claimed lower bound.
Left multiplication by \(s_0^{-1}\) for \(s_0\in S\) places every entry over \(H\) and preserves \(|Y|\).
If \(H\) were virtually cyclic, C1895 (6) and injectivity would give normalized mass at most \(2\log K/(a_0 L)\), a contradiction.

Throughout (10), \(R e^{-a_0L/2}\) tends uniformly to zero, while \(R^{-1/k}\le P^{-1+\beta/2}\) and \((1+\log R)/R=o(P^{-1+\beta})\).
This gives both inequalities, including the scalar growth \(P^{\beta/2}\) at the rounded lower endpoint.
At the shorter scale \(R=\lceil A P^{k(1-\beta)}\rceil\) a sufficiently large fixed \(A\) separates the two traces directly.
The exact walk comparison forces an identity absent in the free group, and its shortest period still passes both tests.
For counting classes, the discarded lengths cost \(O_K(c_3B_R)\) after normalization by \(2k\).
The remaining contribution per class is at most \(4lq^{-l}\lesssim \log(2+B_R)/B_R\) by geometric decay.
This proves the class bound with the stated distinction between edge occurrences and scalar words of unit coefficients.

### Simultaneous translations and sources

Collecting the restricted columns in the scalar case preserves their summed squared norms, including after any common left multiplication, by evaluation on the initial identity vectors.
Thus \(\tau_G Z=d_0-o(1)\) and \(\tau_G(A_R Z)\ge(1-o(1))d_0\) uniformly in the stated range.
In particular \(\rho_R>0\).
The polynomial degree gives the support bound, and positivity bounds every coefficient by \(\rho_R\).
For a given \(g\) and eligible \(j\), distinct cosets specify the unique \(i\) and the coefficient at \(w_i^{-1}g w_j\) in \(B_{ij}\).
Cauchy–Schwarz followed by Parseval gives the weighted bound on \(Z\) since \(\mathrm t_\Gamma(B^2)\le d_0\).
The contribution on \(E\) costs at most \(d_0/4\) by positivity of \(Z\).
Outside \(E\cup F\) the weighted sum of squares for \(A_R\) is at most \(d_0/16\) since \(\|A_R\|_2^2\le\rho_R\).
This gives the norm estimate on \(F\).
Applying the weighted pairing to all of \(E^c\) at once forces the sum on \(F\) to be at least
\(((3/4-o(1))^2-1/16)d_0\), sufficient for the exact constant in (12).

The disjoint initial spaces on the cancellation part and disjoint final spaces otherwise give the free bound \(2\).
Unitary translation, partition and Cauchy–Schwarz give \(2\sqrt r\) on a cover by \(r\) translates, yielding the stated \(1/16\) after squaring.
Along transfer sequences with \(R\to\infty\), a subsequence with \(\rho_R\) bounded below would retain distinct labels and fixed coefficients in a torsion-free marked limit.
Moment convergence and the closed interval upper bound for weak convergence give a positive atom at zero by shrinking the intervals.
The nonzero coefficient vector has positive squared norm, giving rank strictly between zero and one.
Under the scalar injectivity assumption this forces \(\rho_R\to0\), so the lower bound on the norm comparison constant diverges and the support must grow by the elementary bound \(\sqrt{|F|}\).

I found no missing source input at these uses.
I used the reviewed dependency results at the scopes below, without a new audit of all their antecedents.
The [GIL07 locators in L16](../../ledger/Yin_L_A0016_v1.md#setting-and-inspected-sources) identify the periodic formula, and the DR97 source unit identifies Haa79, Lemma 1.4.
Both adaptations are proved locally.
I checked the recorded source scopes and did not re-audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2053_v1.md#statement) | All graph choices, normalizations, singular cases, uniformity, (1)–(4), (8) and every stated consequence under (9). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2053_v1.md#argument) | Whole proof through (12), including the exact walk comparison, repetition error, logarithm, rate, arithmetic bounds, classes, Fourier estimates, coverings and marked limit. |
| [Finding](#finding) | [C1757](../../claims/Yin_C_A1757_v1.md#decision-reviewed-local-squares) | Fejér polynomial evaluated at the squared scaled singular value, including its value at zero. |
| [Finding](#finding) | [C1483](../../claims/Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | The four-regular tree energy bound for the auxiliary free pair. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Omitted-zero integral determinant bound on finite permutation approximations of the free comparison. |
| [Finding](#finding) | [C976](../../claims/Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Universal upper rank and free Haar equality for a square pencil over the scalars with zero constant term. |
| [Finding](#finding) | [C1740](../../claims/Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Positive words of length one and rank \(k\) in (2), with uniformity supplied by the bounded integral lists. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Successive outputs, surviving inputs, gate and wire counts for the repeated circuit. |
| [Finding](#finding) | [C2006](../../claims/Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Prescribed columns, parameters and distinguished entries, plus (5), (7), (11) and the upper norm bound of (12) on translated subsums. |
| [Finding](#finding) | [C2023](../../claims/Yin_C_A2023_v1.md#decision-reviewed-synchronized-cosets) | Early row count (2), tail and corner isometry in the proof of (1), independent of the scalar divisibility hypothesis. |
| [Finding](#finding) | [C1895](../../claims/Yin_C_A1895_v1.md#decision-reviewed-inverse-moments) | Integral estimate (6) on a virtually cyclic support subgroup after left translation and exclusion of the kernel. |
| [Finding](#finding) | [L16](../../ledger/Yin_L_A0016_v1.md#a-finite-nonbacktracking-determinant-correction) | Comparison and attribution for the Bass formula, with the signed multigraph calculation checked directly. |
| [Finding](#finding) | [DR97 U005](../literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) | Attribution and normalization of the degree-one free bound, also verified directly. |
