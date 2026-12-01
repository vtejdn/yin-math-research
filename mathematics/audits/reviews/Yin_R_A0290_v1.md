---
author: Yin
---
# A unique return in one three-transverse family: independent review

## Whole finding

At 2026-12-01T23:44 UTC, an agent outside the development of C_A0374_v2 and cyclic_three_transverse_probe.py independently reviewed the complete fixed [statement](../../claims/Yin_C_A0374_v2.md#statement), [argument](../../claims/Yin_C_A0374_v2.md#argument), new native source and its J documentation for Yin.
No D28 or development discussion was read.
The reviewer formed the mathematical judgment before consulting the candidate assessment.
The prior independent review of C374 v1, the accepted C108 projective model and the unchanged complete normalizer were reused only at their applicable interfaces.
The new positive and negative deductions, finite target bounds, full native source and every new recorded coefficient and comparison were checked in this review.

The full stated equivalence is proved for all integer triples:
\[
 bc^na^2=c^iac^j\quad\Longleftrightarrow\quad(n,i,j)=(0,-1,0).
\]
No blocking mathematical or implementation error was found.
The conclusion concerns this exact word family and its specified target double coset.
It neither classifies all three-transverse products nor establishes normality or absence of cancellations with other occurrences.

### Splitting and the positive range

The fixed conventions agree with the previously checked splitting: the constant matrix is the Fourier conjugate of \(\operatorname{diag}(\alpha,\alpha^4,\alpha^2)\), and the linear matrix is \(x\operatorname{diag}(1,\omega,\omega^2)\).
For the actual letters a and b, the constants are respectively \(\theta^4\) and \(\theta^3\), with traces zero and one.
The displayed off-diagonal constants are nonzero and the matrix multiplication order is precisely \(L_\beta Q^nL_\alpha^2\).
The square is an ordered matrix square, not an entrywise square.

Each positive generator has reduced norm \(1+s\).
A proposed group equality gives a projective scalar in \(K=\mathbb F_2(s)\) before the splitting extension.
Its cube and rational valuations force it to be \((1+s)^h\), with integer h and \(3h+i+j=n+2\).
This uses unique factorization in K and its absence of a nontrivial constant cube root of one, not a choice of cube root after extension.
The target off-diagonal orders are exactly \(h,h+i,h+j\).
At the distinguished diagonal position, trace zero makes the remaining factor a unit, so there is no additional order.
This verifies the positive norm count and all target valuation constraints.

For every n at least three, the distinguished channel is zero modulo the cube of the local parameter.
The other constant channels have order three in F4, and binomial parity through degree two depends only on n modulo four.
Thus all positive local jets depend only on n modulo twelve throughout this unbounded range.
The fixed left matrix and squared right matrix preserve the dependence.
Every one of the eighteen off-diagonal entries per case has the claimed visible category order.
The complete residue table gives \((2,0,0)\) at residues 0 and 6, \((1,0,0)\) at 3 and 9, \((0,1,1)\) at 1,4,7,10, and \((0,0,0)\) at 2,5,8,11.
Their sums are at most two, contradicting \(h+\ell+r=n+2\) for every n at least three.
No invisible higher-order category is used as an exact valuation.

### The negative range is proved for every magnitude

For n=-m, multiplication by the central factor \((1+s)^m\) clears all denominators and replaces the three diagonal channels by \((d_1d_2)^m,(d_2d_0)^m,(d_0d_1)^m\).
The central exponent becomes H=h+m.
The original norm equation is \(3h+i+j=-m+2\), and consequently the cleared equation is exactly \(3H+i+j=2m+2\).
Thus the category orders must sum to \(2m+2\), rather than the positive-range count.
All polynomial valuation arguments are applied after this clearing.

At the place \(d_k=z\), the k-th cleared channel is \((1+z+z^2)^m\), a unit for every positive m.
The other two channels have order m, so for m at least three they cannot cancel terms of orders zero, one or two after multiplication by the surrounding polynomial matrices.
The distinguished diagonal entry of \(L_\beta\) is exactly z and its off-diagonal entries are nonzero constants.
The distinguished diagonal entry of \(L_\alpha^2\) is exactly \((1+z)^2\).

The relation \(XC_\alpha=C_{\alpha^2}X\) in the diagonalized basis gives
\[
 (C_{\alpha^2})_{kj}=\omega^{k-j}(C_\alpha)_{kj}.
\]
For j different from k, using \(1+\omega^{j-k}=\omega^{k-j}\) then gives precisely
\[
 (L_\alpha^2)_{kj}=\omega^{k-j}(C_\alpha)_{kj}z.
\]
The diagonal cross terms cancel in characteristic two, and \(\operatorname{Tr}(\alpha^2)=0\), giving the stated diagonal square.
These are exact polynomial identities, not merely computations at finitely many exponents.

The surviving channel therefore has orders one, two and zero in the three off-diagonal categories, respectively.
Its leading coefficients are nonzero, while each other channel has order at least three.
Hence \((H,L,R)=(1,2,0)\) for every m at least three, contradicting the required sum \(2m+2\).
The four negative native records check the implementation; this unit and leading-order argument supplies the full negative-integer coverage independently of any sampled range.

### Exhaustive finite targets and the converse

For each n from -2 through 2, the corresponding left matrix is polynomial after the stated normalization.
Write K=n+2 for nonnegative n and K=-2n+2 otherwise.
The off-diagonal orders give \(h_0\ge0\), \(i,j\ge-h_0\), while the distinguished diagonal gives \(K-2h_0\ge0\).
Together with \(3h_0+i+j=K\), these yield exactly the finite target range (6), including all endpoints.
No arbitrary search cutoff replaces a target-exponent proof.

Independent reconstruction found 22,12,5,7,12 candidate targets at n=-2,-1,0,1,2, respectively, for 58 comparisons in total.
All five left normal forms match the fixed table: cEAC, bdbC, dF, bcaa and bccaa.
Every target normal form and equality flag was compared, not only the successful case.
The sole match is n=0,i=-1,j=0, with cleared central exponent one.
The actual triangle identity \(ba=c^{-1}\), multiplied on the right by a, proves the converse; both sides have normal form dF.
The finite bounds together with the two unbounded arguments cover every integer triple.

The final Laurent interpretation uses these actual group labels: within this specific family, only the internal coefficient at exponent zero lands in CaC, at \(c^{-1}a\).
It makes no claim that this contribution is independent of other word patterns.
No characteristic-two linear relation is interpreted as a complex group-ring relation.

### Native inspection and independent reproduction

The complete new source was inspected, including neighbor imports, ordered matrix multiplication, polynomial powers, positive and cleared-negative channels, category assignment, finite ranges, normalizer calls, time-cap status, all assertions and serialization.
The helpers are imported without executing their guarded default runs.
The default output path was checked to use the containing J name and resolve to the documented same-J output.
The cooperative cap is checked between jet records and finite-exponent cases; a stopped run retains resource_stop rather than the complete status used by this finding.

The independent execution was:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/cyclic_three_transverse_probe.py --seconds 120 --output mathematics/computations/outputs/Yin_J_A0005/cyclic_three_transverse_probe_independent.json
~~~

With assertions enabled, default jet order two and the 120-second cooperative cap, it completed in 0.042486 seconds.
It retained all twelve positive records, four negative records, five finite cases and the unique stated hit.
This is the reviewer's execution, distinct from the author's development timing.

A separate interactive implementation reconstructed the tower-field arithmetic by polynomial reduction, directly Fourier-conjugated the original coefficient and cyclic matrices, formed complete polynomials in x by repeated multiplication, and only then substituted at each local place.
It did not import the new native program or its arithmetic functions.
All 864 retained coefficients in all sixteen jet records matched, together with every valuation, residue, period, norm-count label and consistency flag.
The exact local polynomial factors for the negative all-m proof were also reconstructed before exponent sampling at all three places: the surviving channel is \(1+z+z^2\), the squared diagonal is \(1+z^2\), and the six required off-diagonal entries are nonzero scalar multiples of z.

The checker regenerated the 98 triangle rules and used iterative rightmost reduction, reusing the accepted termination and confluence theorem at its previously independently inspected scope.
All 58 candidate comparisons and the triangle control matched the native result.
The checking summary is `mathematics/computations/outputs/Yin_J_A0005/cyclic_three_transverse_probe_independent_checks.json`.
Both independent JSON files are replaceable outputs of these performed checks.
The bound native source and mathematical inputs provide the formal reproduction basis.
No old large word-ball computation, unrelated probe or additional research branch was run.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Target statement](../../claims/Yin_C_A0374_v2.md#statement) | Complete equivalence for all integers n,i,j in precisely the stated word family, with its unique solution. |
| [Whole finding](#whole-finding) | [Target argument](../../claims/Yin_C_A0374_v2.md#argument) | Whole splitting and scalar argument, positive periodic proof, all-negative normalization and leading-order proof, finite bounds, complete comparisons, converse and limits. |
| [Whole finding](#whole-finding) | [Negative proof](../../claims/Yin_C_A0374_v2.md#negative-exponents-require-a-different-normalization) | Correct central clearing and changed norm count, exact squared-matrix identities and noncancellation of the leading terms for every m at least three. |
| [Whole finding](#whole-finding) | [Finite exhaustion](../../claims/Yin_C_A0374_v2.md#all-remaining-target-exponents-have-a-proved-finite-range) | Necessary exhaustive target bounds, all five remaining exponents, all 58 actual word comparisons and unique match. |
| [Whole finding](#whole-finding) | [New native probe](../../computations/programs/Yin_J_A0005/cyclic_three_transverse_probe.py) | Complete source, bounded separate-output execution, all sixteen recorded jet arrays and all finite candidates, with independent reconstruction. |
| [Whole finding](#whole-finding) | [New README section](../../computations/programs/Yin_J_A0005/readme.md#first-three-transverse-cyclic-return) | Actual inputs, ordered helpers, normalization, default path, cooperative cap, reproduction and precise single-family scope. |
| [Whole finding](#whole-finding) | [Unchanged finite-field helpers](../../computations/programs/Yin_J_A0005/cyclic_laurent_probe.py) | Pure GF8/GF64 and local polynomial helpers reused at their independently checked interface; the old whole probe was not rerun. |
| [Whole finding](#whole-finding) | [Unchanged normalizer](../../computations/programs/Yin_J_A0005/verify.py) | Rule generation and normal_form interface only, with every new actual comparison independently reconstructed. |
| [Whole finding](#whole-finding) | [Declared cyclic input](../../claims/Yin_C_A0374_v1.md#decision-reviewed-sharp-cyclic-separation) | Accepted splitting, norm and local valuation conventions only; no assumption of the new three-transverse conclusion. |
| [Whole finding](#whole-finding) | [Splitting interface](../../claims/Yin_C_A0374_v1.md#the-splitting-matrices-at-the-three-cyclic-zero-places) | Exact basis order, Fourier constants, generator parameters and local zero-place conventions. |
| [Whole finding](#whole-finding) | [Previous independent cyclic review](Yin_R_A0287_v1.md#whole-finding) | Reused evidence for those unchanged mathematical and arithmetic interfaces, not evidence for the new positive or negative deductions. |
| [Whole finding](#whole-finding) | [Declared exact-word input](../../claims/Yin_C_A0105_v2.md#decision-exact-balls) | Actual presentation and complete word equality/distinctness only; no bounded unique-product premise. |
| [Whole finding](#whole-finding) | [Normal-form mathematics](../../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system) | Established rule validity, termination and confluence supporting all new finite word comparisons. |
| [Whole finding](#whole-finding) | [Declared model input](../../claims/Yin_C_A0108_v1.md#decision-skew-triangle-model) | Actual projective representation, central field and generator constants, without a complex algebra representation. |
| [Whole finding](#whole-finding) | [Model statement](../../claims/Yin_C_A0108_v1.md#statement) | Exact representation and field conventions underlying both signs of the norm argument. |
| [Whole finding](#whole-finding) | [Division-algebra interface](../../claims/Yin_C_A0108_v1.md#the-skew-division-ring-and-the-triangular-products) | Central dimension, skew relation, constants and central relator factor reused for the ordered splitting and scalar equations. |
