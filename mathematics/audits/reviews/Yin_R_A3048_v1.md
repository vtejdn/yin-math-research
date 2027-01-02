---
author: Yin
---

# Odd periods and polar loss for permutation actions

## Finding

At 2027-01-02T08:28 UTC an isolated agent who had no part in the proof development independently reviewed the full statement and argument of C3053 v1 for Yin.
The agent received the fixed mathematics and the A0006 v2 contract with the rules for this initial review, without earlier findings, assessments, development discussion or author defenses.
The review covers all new steps and the applicability of the specified upstream inputs.

**Mathematical finding.**
The proof establishes (3) and (4) under (1) and (2), and the uniform bound (5) in the stated action with \(H_+\).
No gap was found.

For (6), fixing a weak order also fixes the order of its \(r\) repeated classes.
There are at most \(\binom nr\le\binom nq\) assignments for these when \(q\le n/2\).
A singleton on disjoint supports cannot contribute.
On the infinite cycle, process the classes in decreasing displacement, keeping the already processed letters in their original product order.
Above the last occupied coordinate of a singleton the processed product must be the identity.
At that coordinate it must be nonidentity, since inserting a single nonidentity value in a product equal to the identity gives a nonidentity conjugate.
This determines the displacement even for noncommuting lamps.
The moment bound at threshold \(\delta\) is therefore at most \((4eq/(\delta^2 n))^q\), which is exponentially small for the stated choice of \(q\) once positive.
In (7) the low parts of the off-diagonal terms cost at most \(m^2\delta=\kappa/4\) in norm.
The intersection of the high-part kernels loses at most the sum of their ranks, with multiplier \(w/k\) for the repeated scalar operator.
Its form lower bound \(3\kappa/4\) excludes a nonzero intersection with the spectral space through \(\kappa/2\).

The finite-support criterion applies separately to \(\Gamma\) and to \(\langle c\rangle\).
Commutation with the permutations preserves the respective finite-orbit subgroups.
Left multiplication first by the inverse \(J\)-component and then by the inverse finite-site part gives a representative whose uniqueness follows by taking the ratio of two such representatives.
Grouping on the left works by subgroup bimodularity even when \(J\) mixes sites.
The finite tuple orbit and the finitely many finite-cycle entries give a common period for the regrouped coefficients of \(aA\), hence for \(Y\).
If all finite site cycles are odd, each label in \(K'\) has odd period, so removing the power of two from a period of \(Y\) preserves the Fourier invariance label by label.

In the first normalization the sum over tuple images is invariant and \(R^2\ge mE_K X\ge X\).
The factorizations of C2980 v2 apply, and \(P=R^{-1}XR^{-1}\) is an affiliated unit directly by injectivity.
The coisometries before and after cancellation have the same respective initial projections, preserving \(\eta\).
The inverse step of C2987 gives \(\kappa=\exp(-2^L(\log(m|I_0|)+2d))\) as a possible lower bound, where \(L\) is the maximum word length in \(I_0\).
It only uses the contraction, the compressed quadratic inequality and the inverse-word average.
Thus neither ratio test nor the stabilizer restriction of C2985 enters here.
Bimodularity gives \(Y=R Y_1 R\), so both invariances in (2) pass to the normalized data.

The second grouping gives \(aP\le mY_1\), and the finite tuple orbit under \(c\) supplies a common even power \(\rho=c^{2l}\), \(l\ge1\), fixing the coefficients \(E_i\).
Consequently \(A_0\) is an injective contraction with coefficient Gram sum \(I/m\).
Each nontrivial remaining ratio meets an infinite \(\rho\)-cycle, giving C3051 (1) with exponent one by (7).
For \(Z=(aP)^{1/2}Y_1^{-1/2}=\sqrt m\,W A_0^{1/2}\), the product \((\rho Z)Z^{-1}\) equals the change of \(aP\) under \(\rho\).
Its absolute logarithmic integral is at most \(2l\eta\) by C3048 (3), and removal of the two unitary factors leaves exactly the relative operator of C3051.
This gives \(A_0,Z\in\mathcal G_1\).
The period of \(Y_1\) gives the change under \(c^h\) as \((c^h Z)Z^{-1}\).
Multiplying on the left by the \(c^h\)-translate of the change under \(c^{1-h}\) gives (8), since \(1-h\) is even.
Writing \(D_g=(gP)^{1/2}P^{-1/2}\) and \(T\) for the normalized polar product, one has
\[
 |D_a^{-1}|^2=e^d T D_bD_a^{-1}.
\]
Here \(T\in\mathcal G_0\) and \(D_bD_a^{-1}\in\mathcal G_1\), so both generator changes lie in \(\mathcal G_1\) before any moment estimate for \(P\).

For nonempty \(E\), cancellation of the path prefix and reversal in law of the independent letters allow C2983 (8) on each infinite site orbit.
Summing the collision bounds over the pairs of even times gives \(O(|E|^2N^{3/2})\).
Independent selection at probability \(\lambda/\sqrt N\) leaves expected size minus expected pair count at least \(\lambda\sqrt N/2\) for the chosen \(\lambda\).
Deletion followed by selection of a common tuple image gives the required \(n\) times in length \(O(n^2)\).
The proof of (7) works with this common translated tuple and the disjoint translated ratios.
If \(E\) is empty, the first normalization already gives \(P\ge\kappa I\).

The Gram of \(B_*P^{1/2}\) dominates \(nS\), so the spectral subspace comparison of C3051 (4) gives (9) as soon as \(e^{-t/2}<\kappa/2\).
The successive changes are \(w_j D_{d_j}\), with inverse-letter changes obtained by translating inverses.
The sum \(F_*\) dominates each logarithmic increment tail and has finite integral with weight \(1/\log(e+v)\).
Clipping the \(M-1\) adjoining factors costs at most \(MbF_*(b)\) after integration.
Compression with the summed auxiliary trace costs at most \(4M\int_{r/(8M)}^b F_*(v)\,dv\) by the positive-part estimate in C3051 (5).
Since \(bF_*(b)\le2\int_{b/2}^b F_*(v)\,dv\), the two costs together give the factor \(6M\).
On each stated interval \(M=O(2^{2j})\), so the cubic denominator leaves \(O(2^{-j})\) times the integral of \(F_*\) over an interval with \(\log(e+v)=O(2^j)\).
The enlarged intervals have bounded overlap and the exponential errors are summable.
This proves \(P\in\mathcal G_3\), permitting C3052 with \(\beta=3\) and (8).
The resulting \(\eta=d>0\) excludes square factors and equal initial projections by C3048.

For each \(0<q<1\), the cubic weight controls \(qt^{q-1}\) at infinity.
C2986 (4) now gives equivalence of finiteness at that order for the negative logarithms of \(X\) and \(E_K X\), since both kernels vanish and \(E_K P\ge\kappa I\).
This compares the sets of finite orders and does not guarantee every such moment for the original matrices.

On the coset orbit \(\Gamma/H_+\) the stabilizer at height \(j\) is generated by the \(c_i\) with \(i\ge j\).
Thus \(c_0\) fixes the original positions and only moves height-one coset sites in the successor, each in an infinite cycle.
One can use \(h=l=1\), \(I_0=\{e\}\) and \(\kappa=1/m\).
The bound \(2\eta\le2d\), the weighted product estimate of C3052 and the fixed scalar rescalings control the two generator changes uniformly.
Every nonidentity original ratio meets an infinite \(a\)-cycle.
Hence (7) applies directly to consecutive powers with constants depending only on \(k,w,m\), and C3051 with \(\alpha=\epsilon=1\) yields (5) with the claimed dependence.
Threshold atoms do not affect the integral.

**Sources and limits.**
The fixed inputs below supply the cited steps at their stated scopes.
I found no missing substantive attribution in the new argument.
This review takes the earlier results as inputs and checks their uses without recertifying their full proofs or external sources.
The normalized trace and weighted tails here do not establish ordinary logarithmic integrability or either general lower bound in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3053 v1 statement](../../claims/Yin_C_A3053_v1.md#statement) | All hypotheses, loss, moment orders and uniformity for the two actions. |
| [Finding](#finding) | [C3053 v1 argument](../../claims/Yin_C_A3053_v1.md#argument) | Entire proof including (6)–(9), both normalizations and the special case. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Compare trace convention and scope only. |
| [Finding](#finding) | [C2985 v1](../../claims/Yin_C_A2985_v1.md#which-coordinates-can-mix) | Right coset representatives and the finite-orbit description. |
| [Finding](#finding) | [C2980 v2](../../claims/Yin_C_A2980_v2.md#applying-the-estimate-to-7) | Invariant factorization, exact identity and preservation of loss. |
| [Finding](#finding) | [C2987 v1](../../claims/Yin_C_A2987_v1.md#a-positive-lower-bound-after-normalization) | Inverse step with the actual tuple list in (5)–(6). |
| [Finding](#finding) | [C2986 v1](../../claims/Yin_C_A2986_v1.md#statement) | Bounded relative factorization and comparison (4) at zero kernel. |
| [Finding](#finding) | [C3048 v1](../../claims/Yin_C_A3048_v1.md#statement) | Polar loss bound, zero-loss cases and even powers in (3). |
| [Finding](#finding) | [C3051 v1](../../claims/Yin_C_A3051_v1.md#a-lower-spectral-bound-in-measure) | Estimate (2) for the normalized successor and for the height shift. |
| [Finding](#finding) | [C3051 v1 column proof](../../claims/Yin_C_A3051_v1.md#argument) | Transfer of (4)–(5) to selected times and varying one-step changes. |
| [Finding](#finding) | [C3052 v1](../../claims/Yin_C_A3052_v1.md#statement) | Group properties and the two-successor criterion. |
| [Finding](#finding) | [C3052 v1 argument](../../claims/Yin_C_A3052_v1.md#argument) | Product tail bound and polar identity before the moment hypothesis. |
| [Finding](#finding) | [C2983 v1](../../claims/Yin_C_A2983_v1.md#an-inverse-word-avoiding-finitely-many-cosets) | Estimate (8) for even steps on infinite site orbits. |
| [Finding](#finding) | [C3049 v2 action](../../claims/Yin_C_A3049_v2.md#the-action-with-one-inverse-image-at-each-height) | Height action and position convention with the stated relaxation on lamps. |
| [Finding](#finding) | [C3049 v2 argument](../../claims/Yin_C_A3049_v2.md#argument) | Height stabilizers and the order count underlying its (6). |
