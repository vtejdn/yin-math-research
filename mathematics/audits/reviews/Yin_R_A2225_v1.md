---
author: Yin
---

# Independent review of the one-translation test and the graded space for A0009 v4

## Claim finding

At 2026-12-29T05:43 UTC I found the full [C2258 v1 statement](../../claims/Yin_C_A2258_v1.md#statement) proved by its [argument](../../claims/Yin_C_A2258_v1.md#argument).
I reviewed both findings for Yin as an isolated agent with no part in development or repair.
I formed my first conclusions from the contracts, proofs, mathematical inputs and cited source material before consulting earlier project findings.
I received no development dialogue or author defense.
I then compared the independent findings bound below with their actual uses.

Both findings use the following Git blobs.

| Input | Blob |
| --- | --- |
| A0009 v4 contract file | `7455c53de7851254b6bc0d2ec95b414c8fceedda` |
| C2254 v2 | `96e6f0a7997d45a1b095cb143781f18b3e33914f` |
| C2257 v1 | `fbe6cf9e91c4b5cc2acc1828de170f3f64273270` |
| C2258 v1 | `2294c2ee276aa41f5f32148eadb44514a12bafab` |
| R2224 v1 | `1afdee65afbaacc8989287dc985e1a1f57250614` |

The other bound repository texts are at commit `9a193c513715eee8b44441df05cfd8c73d19f61d`.
Local originals are identified by edition and passage below.

### Quantifiers and the two directions

The matrix trace is summed in both original complex questions, so a rectangular input with \(d\) columns has rank \(d-\nu\).
A0004 v1 and v2 have the same complex assertion, with no restriction to cellular matrices.
The support subgroup suffices for A0001 by right cosets.
In the finitely presented case the reduction keeps the original group until a construction preserving finite presentation is available.

The row and column term bounds give \(\|B\xi\|^2\le9\|\xi\|^2\) by applying Cauchy–Schwarz in each row and counting each input at most three times.
Terms that coincide after evaluation cause no problem.
For nonzero \(B\), the sum of squared integral coefficients is at least one, so \(\mu\ge1/(3m)\) for the three scaled copies.
The dyadic size accommodates all \(3n\) inputs in the first quarter and \(j=3n-2\ge1\).
The free and direct products preserve torsion-freeness by normal forms and coordinate projection, and finite presentations by adjoining generators, relators and the necessary cross commutations.
The free substitutions are finite and reducing each alternating word takes just finitely many original word tests.
This gives rational arithmetic at finite times, with the two signs from C2254 v2 and positivity of the trace polynomial.

Write \(r=3(n-\nu(B))\) and \(N=j+1\).
At integral rank either \(r\le j-1\) or \(r=N+1\).
In the first case C2257 (4) gives
\[
 S_L\le\frac{3n-3}{9n+3}<\frac13
\]
since \(j-r\ge1\) and \(m-r\ge9n+3\).
The same case gives \(xx^*\le6NYY^*\).
In the second case the scalar spectral theorem gives \(\theta_K\uparrow N+1\), so the cutoff below gives both the gap and a drop of \(a_l\).
The two open ranges give bounded solutions and summable coefficients and Laplacian norms, with zero right side and zero weights for the zero input.
Rational finite vectors are dense, so they detect any strict violation of the first operator inequality.
At integral rank a violation forces the second case and its finite witness.

If the relevant complex assertion fails, C781 tests 1 and 2 give a pencil with \(4/9<\nu(B)<5/9\) on the restricted marking in that row.
The disjoint diagonal letters and signed constant entries satisfy the larger list as well.
Hence \(j+1/3<r<N-1/3\), and C2257 gives \(S_L\to\infty\) and
\[
 a_l\ge\frac{\mu}{m}\frac{N-r}{N}>\frac{1}{9m^2N}.
\]
No \(\theta_K\) exceeds \(r\).
The optimum \(w=1\) excludes every finite bound by \(YY^*\), since such a bound \(C\) gives \(w\le C/(1+C)\).
Rank below \(N\) excludes the lower gap for \(Z^*Z\).
Both limiting traces are positive, so \(f\) has positive distance, \(u_l\) has positive limit and C2254 v2 (5) gives one strictly positive lower bound for all \(L_l\).
This also rules out the weakest varying-state test.
The equivalences are over the whole selected family.
They require neither detection of every fractional rank at one matrix nor a transfer on the same original group.

### Finite certificates

The low part below \(s=1/(12nK)\) contributes at most \(3nKs=1/4\) to \(\theta_K\).
Thus the strict witness leaves more than \(N+1/4\) units of mass at or above \(s\).
After padding and conjugation the normalized trace \(q\) of the cutoff projection exceeds the normalized column trace \(b=N/m\) by at least \(1/(4m)\).
The projections are free by C1693 and the substitutions in C2254 v2.
The smaller corner has no kernel and its lower edge is at least \((q-b)^2/4\) by rationalizing the difference of the two square roots.
Multiplying by \(s\) gives the claimed \(1/(768nm^2K)\) bound.
Taking the norm of the complementary power gives the exponential estimate at \(l+1\).

The preceding bound for \(r\le j-1\) used no integrality.
Thus \(S_L>1/3\) forces \(\nu(B)<1\).
At zero nullity, take \(s=64m^2\log(2/\epsilon_n)/k\).
For \(s<1\), mass at least \(N+1/4\) above or at this cutoff would give \(a_{k-1}\le\epsilon_n/2\).
A delayed drop therefore costs more than \(3/4\) units of positive mass below \(s\), yielding (6), with the zero bound sufficient for \(s\ge1\).
The identity \(\mathcal J(T)=6n\log3-6\mathrm t\log|B|\) at zero nullity makes the specified strict threshold with \(3^{8n}\) sufficient under the stated log hypothesis.
No determinant assumption enters the equivalences.

At fixed \(n,L\) the templates are finite and the determinant restriction is decidable on formal polynomials.
The total original word length bounds the queries in any fixed reduction order, even on a table with no extension.
A true marking produces a surviving table at every stage and monotonicity of \(\theta_K\) converts all earlier witnesses to the returned \(h\).
Conversely, from unbounded failing stages one can fix the template on a subsequence and stabilize every finite word ball diagonally.
The limit satisfies the subgroup, normality and positive-root conditions, so its quotient is torsion-free.
The strict antecedent persists because its value is eventually identical, and each fixed \(K\) eventually fits and fails.
This proves the exact halting assertion without a word oracle.
Neither totality nor a uniform search restricted to finitely presented markings follows unconditionally.

### Omissions and sources

Moving only the auxiliary lists by conjugation by \(\alpha^2\) puts their support in the subgroup on \(G\) and the free conjugates indexed from two on.
This misses both unchanged addresses, while the initial readings there were positive for every nonzero input.
Simultaneous transport of the addresses preserves the readings.

Without mixing, \(B=1-b\) has zero nullity since an invariant square-summable vector on an infinite cyclic orbit vanishes.
The two selected copies are orthogonal, so \(B_l=(2-b-b^{-1})/9\) and \(R_l=q^l\) with \(q=(7+b+b^{-1})/9\).
The multiplier equals one only at zero modulo \(2\pi\), with quadratic deficit there.
Hence \(p_l\to0\) but \(\sum p_l=\infty\).
Nonnegative coefficients give \((q^{l+1})_b\ge p_l/9\), forcing divergent accumulated Laplacian trace.
The comparison for \(FF^*\) uses only contraction bounds and gives zero distance with no solution because \(\sum (2/9)p_l\) diverges.
This example belongs to the larger template list.

I found no missing source input or attribution for C2258.
I checked the free projection law at the source as detailed in the completion finding.
C1697 and C1760 supply comparisons of hypotheses only.

## Completion finding

At 2026-12-29T05:43 UTC I found that the full chain satisfies **criterion 1 of the [A0009 v4 contract](../../tasks/Yin_T_A0009_v4.md#contract)**.
I independently checked the construction, separation, omissions and bridge in the same isolated review described above, including the reasoning in the [claim finding](#claim-finding).
This is a conclusion about the mathematical completion criteria.
It leaves the two strong Atiyah assertions open.

### From complex inputs to the sparse family

I compared the torsion-free portions of C779 and C781 directly with R731 and R732.
I use their inspected arguments and interfaces at the bound scopes, without assuming byte identity with the earlier proposal files.
In particular the power in the finite approximation to nullity is inside the trace, as verified in R732.
The older inputs C12, C399 v4, C413, C560, C561 and C774 used here are unchanged from commit `695d1157b6fde220f97222a11c14bb88fc1c6513`.

At \(\ell=1\) the corner is the identity.
An integral test on the prescribed power forces integral projection traces in the rational regular closures on each smaller power by C399 v4 (8) and clearing denominators.
Those closures are division rings by faithfulness and relative inversion.
The common bounded left multiplier in C779 preserves independence, so the alternating tensor is nonzero and hence a unit.
It kills the tensor power of a kernel of a nonzero combination, forcing zero kernel.
For a largest invertible block of size \(a<r\) in C779 notation, \(h=sa\) gives \((a+1)d_h>a d_{h+1}\) and \(\binom{h+1+s}{s}\le\binom{sr+1}{s}\).
Thus the nonzero right multiplier and each nonzero cleared Schur entry are units, excluding any nonzero Schur remainder by maximality.
The empty and full blocks give zero and full rank directly.
Contraposition transfers complex failure to integral failure on a finite power.

After the indicated embedding, if the rational division closure were a division ring, elimination would force integral matrix ranks.
A nonzero singular element therefore gives a bounded positive contraction with kernel dimension strictly between zero and one.
The recursion of C12 uses only actual affiliated inverses and produces the inverse entry used in C779.
The final border has Schur complement \(-c^{-2}z\) at \(\ell=1\).
Clearing denominators and passing to the Gram matrix preserve this kernel.
This verifies the small integral witness used by C781, including finite presentation in the second class.

Tensor powers and direct sums place the nullity strictly inside the desired interval.
In the unrestricted case a rational weak lower bound and finite strict upper witness select a nonempty closed class of markings.
The countable free product and two free associated lists place a representative in the group used for \(J_1\).
In both classes C560 at \(t=2\) preserves the nullity with identity augmentation, and C561 supplies a torsion-free two-generator overgroup with trivial abelianization.
Thus balanced words exist.
By recursive presentability the finitely presented marking occurs as the two fixed words evaluated on an odd orbit pair of C413.
Substitution before linearization preserves zero exponent sums.
The fresh copies and signed unit pivots identify the new kernel with the old one, put letter entries in distinct rows and columns, and give the commuting determinant a signed monomial from the auxiliary pivots with identity Schur complement.
This checks both restricted lists.
The universal embedding uses Chiodo's theorem as checked in R355.
It assumes no construction of \(U\) from free groups by the towers excluded in C1359 v2.

### Grading, signs and separation

Removing the appended assessments and restoring the original selectors in C2254 v2 and C2257 recovers the reviewed blobs `30930bc12ad2c82111007de4c6922ab91b41a9c9` and `4e1ecb8128c57efd9d60422559123f06a062b3f4` of R2221 and R2224 respectively.
I checked the following arguments against those findings.

Trace pairing recovers the labelled matrix coefficients up to the specified matrix normalization.
Constant internal conjugation preserves the pairing and inversion conjugates the mixed coefficient trace.
Thus the weights are symmetric, rational on rational data and supported on the fixed finite support of \(a\).
Each Laplacian term is a nonnegative multiple of a square with zero augmentation.

In each half of the dyadic construction the first diagonal kills the mixed traces, the Walsh squares \(1/m\) average the diagonal traces and the last diagonal kills the remaining off-diagonal traces.
Thus each conjugated centered matrix has centered entries.
Alternating products vanish entrywise in trace by free reduction and trace-square approximation as in C1693 and R1653.
Combining the two middle letters and changing the two specified generators preserves freeness over \(G\).
The leading bits vanish on the first quarter, giving \(AP=0\).
The bit shifts and signs fix the relevant entries and permute the words in C2254 v2 (6) transitively, including inverses.
The Walsh minus sign therefore makes the coordinate covariance \(-U_{g_v}/2\).

For (8), the derivative of each centered alternating word has a centered nonempty alternating factor on one side of each term.
The differentiated series converges absolutely by the \(2l\|A\|\) bound at \(0<z<1\).
Cyclicity kills \(\varphi(PMA)\), and \(\varphi(AM)=tu\) gives both identities.
Subtracting the corner trace \(tu\) and using \(PT'=T'P=0\) gives (9).
Centered constants in the block are centered in the full matrix algebra, so alternating expansion gives block freeness.
The two coordinate projections in the centered mixed moment contribute \(1/k^2\) before multiplication by the block size \(k\).
The coefficient is consequently \(-2/k\) times the block covariance.
The two covariances \(\beta_Eu/(2(1-u))\) and \(-y(1-c)/(2(1-u))\) give the negative \(R\) and positive \(B\) coefficients respectively.
The full block gives \(a_{g_v}=\mu/m\).

In (14) the nonnegative series for \(d_k\) has linear term \(\mu z\) for \(k>0\).
The reciprocal denominators have constant term one, including for a full block, and \(d_0=0\) handles empty \(Y\).
Keeping the first available degrees yields the signed bounds at each time.
Tracial Cauchy–Schwarz and Parseval give the upper bounds, and the two free directions each contribute weight at least \(\mu^3p_lb_l/m^4\).
The degree-four adjacency estimate on every right coset then gives (5).

For \(h=2\), conjugation by \(\operatorname{diag}(1,a_2)\) carries every rectangular square comparison to the corresponding comparison and transports the valuation constraints.
It preserves the abstract integral order, the trace and hence the indicated congruences, even in the ambient factor.
The original two weights are \(1/256\) each on one cyclic direction and its inverse.
Splitting the coordinates gives four weights \(1/1024\) on two free directions and their inverses.
Cyclic intervals give energy tending to zero in the first case, while the tree estimate gives a positive lower bound in the second.
Thus the same observable used in the theorem separates inputs that the ungraded baselines identify.
The comparison forgets internal matrix units and named group tests.
It gives no such identification if these are supplied as additional data.

### Range, endpoints and operational content

Free compression of the support gives summed rank \(\min(r,k)\), by equality of the compressed kernels.
A spectral cutoff of trace greater than \(k\) gives a gap for \(r>k\).
The support in the \(N\)-block remains free from its constants by bounded approximation.
Compressing it to the last coordinate gives the optimal \(w\) from the upper edge or the atom at one, reaching one already at \(r=j>0\).
At \(r\le N-2\) the positive-rank expression gives \(1-w\ge(\sqrt{2(N-1)}+\sqrt{N-2})^{-2}>1/(6N)\).
The reduced factor for \(Yh=x\) intertwines right translations by construction.
Its support gives the strong telescoping limit \(h^*h\).
For \(r>N\) the other tensor block lifts via \(Z(Z^*Z)^{-1}e\).

The generating series with \(u=jd/m\) and \(y=td/(1-d)\) give C2257 (8) and hence (4) by nonnegativity as \(d\uparrow\min(r/j,1)\) for \(j>0\).
The limiting traces satisfy \(p_\infty=(1-r/N)_+\) and \(b_\infty>0\) exactly when adjoining \(x\) increases rank.
The scalar inequality \(s+t-st\le s+t\le2(s+t-st)\) gives the comparison of \(FF^*\) with \(I-M\).
It identifies \(\lim p_lb_l\) with squared distance and bounds every partial sum by \(2\|\xi\|^2\) for a solution \(\xi\).
This separates positive distance from approximate solvability.

At a positive equal-rank endpoint the compressed projection density is comparable to \(s^{-1/2}\) near zero.
At \(r=j\) this gives \(1-d\gtrsim\sqrt t\), so the series for \(b_l\) is integrable in \(z\) despite its divergent sum at one.
At \(r=N\) inverse order forces divergent inverse trace.
Projection of the high spectral space into the uncompressed high space is injective, and imposing orthogonality to the low positive space after applying the support costs at most \(F_A(s)\) in summed dimension.
These are the two directions of C2257 (9).
Integration against \(ds/s\) transfers logarithmic integrability since the equal-trace projection has finite logarithmic integral.
Thus the product tends to zero with divergent unweighted sum at both positive endpoints, giving precisely the intermediate range case.
For \(j=0\) the lower positive endpoint is absent, and the zero matrix has zero right side and weights.
The positive comparisons transfer all the required tests to arbitrary varying states.

The contract's exclusion of tautological reformulations matters here.
C781 already localizes failure to sparse nullities and C413 already has an effective uniform moment test.
Search totality alone would not demonstrate the required advance.
On these explicit inputs an integral rank excludes even the intermediate range obstruction without an input gap, determinant bound, invertible leading block or injectivity test.
One gets either a bounded lift with the explicit domination constant or a gap on the full compressed block.
The finite coefficient antecedent excludes \(r\le j-1\), and the finite trace witness gives an explicit exponential rate even without integrality.
After that antecedent a delayed drop forces a fractional nullity or the quantified logarithmic loss.
These are unconditional estimates for specified finite operators, with finite violations of the domination bound detectable on rational vectors.
In particular one can test the whole family by asking only for approximate solvability, yet a failure of the complex assertion forces a single restricted input with strictly positive distance.
The operator estimates and the one fixed translation supply this separation without using the unknown rank to select admissible inputs.
The placement and cyclic omissions in the claim finding show exactly which readings and range exclusions fail upon dropping those data.
Together with the ungraded separation this verifies all three parts of criterion 1.
No impossibility classification under criterion 2, resolution of either touchstone, or unconditional stopping bound is asserted.

### Source limits

I found no unresolved source dependency or attribution at the inspected uses.
I checked Collins and Kemp, arXiv v3, (1.6) on pages 3–4 directly.
The full trace atoms are \(1-\min(a,b)\) at zero and \((a+b-1)_+\) at one.
The given density and endpoints apply by the joint free moments and faithfulness, with trivial projections treated directly.
I accept this law without auditing its original derivation.
I checked Kesten's Theorem 3, printed page 347, at two generators, giving radius \(\sqrt3/2\) before scaling by four.
The needed tree inequality is also proved locally.
I used the recorded inspections for Voiculescu's Section 5.3 word rule and Douglas's Theorem 1, with the formal calculation and rectangular equivariant factor checked locally.
For the older group constructions and affiliated algebra facts I used the source scopes of the independent findings below.
I did not repeat the underlying literature audits or verify unrelated assertions of those papers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Claim](#claim-finding) | independently reviewed |
| [Completion](#completion-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Claim](#claim-finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | All discrete torsion-free groups, complex rectangular matrices and summed kernel trace. |
| [Claim](#claim-finding) | [A0004 v1](../../tasks/Yin_T_A0004_v1.md#contract) | Original complex assertion invoked by C781. |
| [Claim](#claim-finding) | [A0004 v2](../../tasks/Yin_T_A0004_v2.md#contract) | Same complex assertion for finitely presented torsion-free groups. |
| [Claim](#claim-finding) | [C2258 statement](../../claims/Yin_C_A2258_v1.md#statement) | Both rows, both restrictions, assertions 1–4, finite witnesses, log loss, search and omissions. |
| [Claim](#claim-finding) | [C2258 argument](../../claims/Yin_C_A2258_v1.md#argument) | Entire proof including simultaneous failure, cutoffs, diagonal search and the two omission tests. |
| [Claim](#claim-finding) | [C2254 v2 decision](../../claims/Yin_C_A2254_v2.md#decision-reviewed-two-translations) | Selected signed estimates and separation by the grading. |
| [Claim](#claim-finding) | [C2257 decision](../../claims/Yin_C_A2257_v1.md#decision-reviewed-three-ranges) | Selected range alternatives and quantitative bounds. |
| [Claim](#claim-finding) | [C781 decision](../../claims/Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | The two torsion-free interval tests and their dependencies. |
| [Claim](#claim-finding) | [C781 statement](../../claims/Yin_C_A0781_v1.md#statement) | Fixed marking of the torsion-free group \(J_1\). |
| [Claim](#claim-finding) | [C781 sparse tests](../../claims/Yin_C_A0781_v1.md#sparse-tests-of-the-rank-lattice) | Pencil (1) and tests 1 and 2 at the open interval (4/9,5/9). |
| [Claim](#claim-finding) | [C781 finite tables](../../claims/Yin_C_A0781_v1.md#closed-conditions-on-marked-groups) | Normal subgroup coding, closed conditions and finite witnesses. |
| [Claim](#claim-finding) | [CK14 U001](../literature/CK14/Yin_U001.md#ck14-u001) | Free projection probabilities, atoms and endpoints in the full normalized trace. |
| [Claim](#claim-finding) | [Collins and Kemp](../../literature/pdf/CK14--arxiv-v3.pdf#page=3) | Equation (1.6) and endpoints on pages 3–4 in the cited v3 edition. |
| [Claim](#claim-finding) | [R732](Yin_R_A0732_v1.md#finding) | Independent coverage of the torsion-free sparse witnesses, their construction and source interfaces. |
| [Claim](#claim-finding) | [R2221](Yin_R_A2221_v1.md#finding) | Independent coverage of C2254 v2 including corrected signs, block traces, operator bounds and separation. |
| [Claim](#claim-finding) | [R2224](Yin_R_A2224_v1.md#finding) | Independent coverage of C2257 including optimal bounds, both endpoints and the actual range test. |
| [Claim](#claim-finding) | [C1697](../../claims/Yin_C_A1697_v1.md#statement) | Leading-block hypothesis for comparison only. |
| [Claim](#claim-finding) | [C1760](../../claims/Yin_C_A1760_v1.md#statement) | Injectivity hypothesis for comparison only. |
| [Claim](#claim-finding) | [C2254 v2 columns](../../claims/Yin_C_A2254_v2.md#a-rational-choice-of-columns) | Admissible dyadic choice, labels, signs and (3)–(5). |
| [Claim](#claim-finding) | [C2254 v2 weights](../../claims/Yin_C_A2254_v2.md#group-coefficients-and-the-two-walks) | The actual weights in the cyclic example and the reduced Laplacian. |
| [Claim](#claim-finding) | [C2254 v2 separation](../../claims/Yin_C_A2254_v2.md#what-is-lost-without-the-grading) | Scope of the ungraded example invoked in the claim. |
| [Claim](#claim-finding) | [C2257 equation](../../claims/Yin_C_A2257_v1.md#a-finite-system-and-one-coefficient) | Finite coefficients, tensor equation and marked right side. |
| [Claim](#claim-finding) | [C2257 cases](../../claims/Yin_C_A2257_v1.md#three-alternatives) | Lift, summability, state bounds and positive distance. |
| [Claim](#claim-finding) | [C2257 bounds](../../claims/Yin_C_A2257_v1.md#quantitative-bounds) | Series formula and (5)–(7) including optimal domination. |
| [Claim](#claim-finding) | [C2257 compression](../../claims/Yin_C_A2257_v1.md#rank-spectral-gap-and-domination) | Spectral cutoff freeness, rank, lower edge and optimal projection norm. |
| [Claim](#claim-finding) | [C2257 distance](../../claims/Yin_C_A2257_v1.md#reading-the-range) | Contraction comparison and telescoping estimate even without freeness. |
| [Claim](#claim-finding) | [C1693 decision](../../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Freeness of the cutoff projection from the column projection. |
| [Completion](#completion-finding) | [A0009 v4](../../tasks/Yin_T_A0009_v4.md#contract) | Entire contract, exclusions, non-tautology condition and all three parts of criterion 1. |
| [Completion](#completion-finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | All discrete torsion-free groups, complex rectangular matrices and summed kernel trace. |
| [Completion](#completion-finding) | [A0004 v1](../../tasks/Yin_T_A0004_v1.md#contract) | Original complex assertion invoked by C781. |
| [Completion](#completion-finding) | [A0004 v2](../../tasks/Yin_T_A0004_v2.md#contract) | Same complex assertion for finitely presented torsion-free groups. |
| [Completion](#completion-finding) | [C2258 statement](../../claims/Yin_C_A2258_v1.md#statement) | Both rows, both restrictions, assertions 1–4, finite witnesses, log loss, search and omissions. |
| [Completion](#completion-finding) | [C2258 argument](../../claims/Yin_C_A2258_v1.md#argument) | Entire proof including simultaneous failure, cutoffs, diagonal search and the two omission tests. |
| [Completion](#completion-finding) | [C2254 v2 decision](../../claims/Yin_C_A2254_v2.md#decision-reviewed-two-translations) | Selected signed estimates and separation by the grading. |
| [Completion](#completion-finding) | [C2257 decision](../../claims/Yin_C_A2257_v1.md#decision-reviewed-three-ranges) | Selected range alternatives and quantitative bounds. |
| [Completion](#completion-finding) | [C781 decision](../../claims/Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | The two torsion-free interval tests and their dependencies. |
| [Completion](#completion-finding) | [C781 statement](../../claims/Yin_C_A0781_v1.md#statement) | Fixed marking of the torsion-free group \(J_1\). |
| [Completion](#completion-finding) | [C781 sparse tests](../../claims/Yin_C_A0781_v1.md#sparse-tests-of-the-rank-lattice) | Pencil (1) and tests 1 and 2 at the open interval (4/9,5/9). |
| [Completion](#completion-finding) | [C781 finite tables](../../claims/Yin_C_A0781_v1.md#closed-conditions-on-marked-groups) | Normal subgroup coding, closed conditions and finite witnesses. |
| [Completion](#completion-finding) | [CK14 U001](../literature/CK14/Yin_U001.md#ck14-u001) | Free projection probabilities, atoms and endpoints in the full normalized trace. |
| [Completion](#completion-finding) | [Collins and Kemp](../../literature/pdf/CK14--arxiv-v3.pdf#page=3) | Equation (1.6) and endpoints on pages 3–4 in the cited v3 edition. |
| [Completion](#completion-finding) | [R732](Yin_R_A0732_v1.md#finding) | Independent coverage of the torsion-free sparse witnesses, their construction and source interfaces. |
| [Completion](#completion-finding) | [R2221](Yin_R_A2221_v1.md#finding) | Independent coverage of C2254 v2 including corrected signs, block traces, operator bounds and separation. |
| [Completion](#completion-finding) | [R2224](Yin_R_A2224_v1.md#finding) | Independent coverage of C2257 including optimal bounds, both endpoints and the actual range test. |
| [Completion](#completion-finding) | [C1697](../../claims/Yin_C_A1697_v1.md#statement) | Leading-block hypothesis for comparison only. |
| [Completion](#completion-finding) | [C1760](../../claims/Yin_C_A1760_v1.md#statement) | Injectivity hypothesis for comparison only. |
| [Completion](#completion-finding) | [C2254 v2 statement](../../claims/Yin_C_A2254_v2.md#statement) | Entire graded construction, rational basis, signed coefficient bounds and ungraded example. |
| [Completion](#completion-finding) | [C2254 v2 argument](../../claims/Yin_C_A2254_v2.md#argument) | Whole proof from free substitution through trace identities and series to both Laplacian bounds and separation. |
| [Completion](#completion-finding) | [C2257 statement](../../claims/Yin_C_A2257_v1.md#statement) | All three range cases, harmonically weighted test, state versions and quantitative constants. |
| [Completion](#completion-finding) | [C2257 argument](../../claims/Yin_C_A2257_v1.md#argument) | Whole proof including block spectra, domination, endpoints, logarithms, lifts and distance. |
| [Completion](#completion-finding) | [C1258 v2 statement](../../claims/Yin_C_A1258_v2.md#statement) | Unenriched baseline in criterion 1. |
| [Completion](#completion-finding) | [C1258 v2 comparisons](../../claims/Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations) | Scale one and transport of the two comparisons under a ring isomorphism. |
| [Completion](#completion-finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#noncommutative-spaces-and-the-two-principal-examples) | Example B, rectangular Hermitian-square comparisons. |
| [Completion](#completion-finding) | [C1693 decision](../../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Freeness of the entire conjugated algebra from constant matrices. |
| [Completion](#completion-finding) | [C1693 argument](../../claims/Yin_C_A1693_v1.md#argument) | Entrywise centering, dyadic lists and preservation of the trace by free substitutions. |
| [Completion](#completion-finding) | [R1653](Yin_R_A1653_v1.md#finding) | Independent verification of the full algebra freeness and dyadic construction. |
| [Completion](#completion-finding) | [Voi99 U003](../literature/Voi99/Yin_U003.md#liberation-derivation-and-gradient) | Section 5.3 convention for the formal outer product rule. |
| [Completion](#completion-finding) | [Kesten](../../literature/pdf/Kes59.pdf#page=12) | Theorem 3, (4.5)–(4.6) on printed page 347, uniform walk on two free generators. |
| [Completion](#completion-finding) | [C1759](../../claims/Yin_C_A1759_v1.md#fixed-columns-and-their-supports) | Scaling from the normalized walk to the degree-four tree. |
| [Completion](#completion-finding) | [Douglas](../literature/Dou66/readme.md) | Theorem 1 on printed pages 413–414, majorization and reduced factor. |
| [Completion](#completion-finding) | [C781 representatives](../../claims/Yin_C_A0781_v1.md#realizing-the-representatives) | Torsion-free countable free product, embedding and fixed pair. |
| [Completion](#completion-finding) | [C781 pencil](../../claims/Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension) | Kernel preservation, determinant, degree bounds and order of substitutions. |
| [Completion](#completion-finding) | [C781 interval](../../claims/Yin_C_A0781_v1.md#filling-an-interval) | Tensor powers and direct sums in both torsion-free classes. |
| [Completion](#completion-finding) | [C779 tests](../../claims/Yin_C_A0779_v1.md#three-equivalent-tests) | Integral square witness of nullity strictly between zero and one. |
| [Completion](#completion-finding) | [C779 argument](../../claims/Yin_C_A0779_v1.md#argument) | Torsion-free case of the power test, alternation, elimination and final Schur border. |
| [Completion](#completion-finding) | [R731](Yin_R_A0731_v1.md#finding) | Independent coverage of the transfer from complex matrices, small integral nullity and source uses. |
| [Completion](#completion-finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Rational regular-closure projection traces, subgroup inclusions and support dimensions. |
| [Completion](#completion-finding) | [C12](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Realization (13)–(19) at fixed rational coefficient inputs with actual affiliated inverses. |
| [Completion](#completion-finding) | [C774](../../claims/Yin_C_A0774_v1.md#a-single-group-when-uniformity-fails) | Countable free lists, projection and lifting for the two-generator embedding. |
| [Completion](#completion-finding) | [C560](../../claims/Yin_C_A0560_v1.md#statement) | Torsion-free product and identity augmentation at \(t=2\) preserving nullity. |
| [Completion](#completion-finding) | [R505](Yin_R_A0505_v1.md#finding) | Independent verification of the auxiliary group and the reducing summand at \(t=2\). |
| [Completion](#completion-finding) | [C561](../../claims/Yin_C_A0561_v1.md#statement) | Two-generator embedding, absence of finite quotients, finite subgroups and preservation of finite presentations. |
| [Completion](#completion-finding) | [R506](Yin_R_A0506_v1.md#finding) | Independent verification of the two free lists, group embedding and presentation assertions. |
| [Completion](#completion-finding) | [C413 pair](../../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | Odd orbit for recursively presentable torsion-free markings. |
| [Completion](#completion-finding) | [C413 orbit](../../claims/Yin_C_A0413_v1.md#an-orbit-with-prescribed-odd-distances) | Embedding through the countable interval construction and Chiodo’s theorem. |
| [Completion](#completion-finding) | [R355](Yin_R_A0355_v1.md#conjugacy-orbit) | Independent coverage of the orbit construction and applicability of Chiodo v4. |
| [Completion](#completion-finding) | [C1359 v2](../../claims/Yin_C_A1359_v2.md#what-changes-in-the-universal-embedding) | Exclusion of a construction of U by a tower over free groups. |
| [Completion](#completion-finding) | [C413 comparison](../../claims/Yin_C_A0413_v1.md#the-spectral-test) | Existing uniform moment search, for comparison only. |
