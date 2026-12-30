---
author: Yin
---

# Independent review of the projected right modules at the scalar divisibility test

## Finding

At 2026-12-30T11:31 UTC an isolated reviewing agent for Yin checked the entire [statement](../../claims/Yin_C_A2537_v1.md#statement) and [argument](../../claims/Yin_C_A2537_v1.md#argument) of C2537 v1.
The agent had no part in developing the proof and received the fixed mathematics, the specified dependencies, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and applicable instructions without prior review conclusions or development discussion.
I find the argument valid at the stated scope, including the induced maps, overlap tests and conditional trace bounds.
The hypotheses include exact divisibility for the displayed construction.
They give necessary consequences of a proposed scalar realization and leave both torsion-free lower-bound questions open.

### The projected map and its kernel

The [original coordinates](../../claims/Yin_C_A2006_v1.md#the-finite-input-columns) survive at each \(t<m\) since cancellation of \(h^t\) in the identity coset would give a nonzero constant of augmentation zero.
The [closed paths after splitting](../../claims/Yin_C_A2006_v1.md#the-same-translations-at-all-the-original-inputs) constrain both representatives by the same left products, giving finite index of \(B\) without normality.
Each edge intertwines the indicated input and output projections.
Thus each projected part has finite rational output by (14) of C2006, and the bound before its (15) applies before projection for the corresponding source column.
The extra norm factors at \(f=1\) are at most \(\|h^{-1}\|^m\) and \(\sqrt K\), while the coefficient at the new representative is \(-2^{-m}\).
The right action in (2) follows from \(bg=g\phi(b)\) and stability of each target coset under \(\phi(B)\).
Injectivity of \(Y\) on the regular space proves both directions of (1).

Formula (4) follows by multiplying the square summable series by \(h\) successively.
Beyond the support radius of \(f_0\), a nonzero site of \(h^{-1}f_0\) starts positively and prefixing preserves all contributing suffixes.
There are arbitrarily long such sites by rationality and \(f_0\notin hA\).
Closing into a finite-index subgroup keeps the leading coefficient nonzero.
Applying the right-handed argument to \(v_1 h^{-1}\) gives the other factor in (5), since the middle power meets positive letters on both sides.
The leading term still detects nonvanishing for \(d-j=1\).

For induction the \(B't\) coordinates are independent on the negative term of the distinguished row.
When present, the other term acts on those cosets by a permutation with no finite cycle since \(a^q\notin\Lambda\) for \(q\ne0\).
Choosing a coordinate with no occupied predecessor isolates infinite support, and distinct columns for the same automorphism have disjoint distinguished rows in this test.
For the kernel modulo \(M\), choose a nonzero coordinate of minimum order with no predecessor of that order.
Any predecessor contribution then has smaller polynomial degree after the exponential factor is removed.
On a late target row, passing to a common progression fixes membership of each translated argument in \(\Lambda\).
Cyclic reduction leaves fixed end effects, so no sum of the resulting exponential polynomials of degree at most \(m-u-1\) can supply degree \(m-r-1\) at the required base when \(r<u\).
These comparisons are eventual for each fixed choice of coefficients and require no uniform bound on their lengths.

### Overlap and counting

In (8) the finite list of right cosets and bounded positive closing suffixes force finite index of \(B_1\).
For positive loops, comparison along powers fixes the exponent sum of the image by (8a).
At a sequence of lengths \(n\), bounded closing suffixes give at least \(c2^n\) distinct images with positive prefixes of length \(n-O(1)\) and bounded multiplicity per prefix.
An infinite-index finitely generated \(B_2\) would confine these prefixes to a finite set of vertices with uniformly positive probability of exit in bounded time, contradicting their positive proportion.
Reversing (8) at a long nonzero site gives the inverse suffix bound.
Appending long images with either initial letter then rules out any negative letter in a positive loop image in either direction.

The common prefix factorization is cancellation-free because the remaining suffixes have empty common prefix.
Cesàro return frequencies at the roots give equal vertex counts even for periodic walks.
The prefix and suffix frequency bounds then force equality of both cut lengths.
Closing suffixes identify vertices, and the one-letter extensions give inverse directed edge maps.
Positive loops generate the based group by closing each single-edge generator.
Reading inverse paths gives \(\Theta\) commuting with the left sum of the two generators and intertwining the right subgroup actions.
The finite-index support test consequently gives (8b).
After multiplying by \(h^{t-m}\), the finite remainder vanishes eventually on each sequence in (9).
One nonzero sequence first locates the row and forces \(c\in\Gamma\), after which all pairs of endpoints are available for (5) and hence (10) at every \(t<d\).

The [stage coefficients and support bounds](../../claims/Yin_C_A2008_v1.md#restoring-the-input-at-an-interior-stage) survive translation and restriction since the powers of \(h\) are on the right.
Only boundedly many stages contribute in one row, so a gap of length \(C_1\log L\) occurs within \(O(\log L)\) of \(t\) when \(t\asymp P\).
The polynomial support bound forces the two endpoint values of \(T\) to vanish, and [integral division](../../claims/Yin_C_A2006_v1.md#exact-division-in-the-free-group) preserves the factor \((C'_k)^{a_0}\).
For \(d\ge m/2\) take \(t=d-1\asymp P\).
The binomial valuations are \(O(\log P)\), \(Q\) is squarefree and \(\log d_L=o(P)\), so the loss \((t-a_0)\nu_p(C'_k)+\nu_p(d_LQ)\) is uniformly \(o(P)\).
Any deficient valuation of \(C'_l\) would cost at least \(t\) in the augmentation identity.
Augmentation and the coefficient bound give the other inequality in (7).
The [signed binomials](../../claims/Yin_C_A1108_v1.md#triangles-and-interpolation) enter the [two-copy output](../../claims/Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) with equal multiplicity per index.
The exceptional prime set in the test on \(b_k+1\) is common to all shifts up to \(J\).
The bound \(P^{2/3+o(1)}=o(s)\) therefore excludes every positive shift simultaneously outside \(o(D)\) sources, and equal indices give equal signs.

I checked the stronger gate exponent against [the outer and middle costs](../../claims/Yin_C_A1108_v1.md#circuit-conventions-and-the-scalar-middle-matrix), [diagonal lines](../../claims/Yin_C_A1108_v1.md#computing-the-diagonal-lines) and [off-diagonal terms](../../claims/Yin_C_A1108_v1.md#organizing-all-off-diagonal-terms).
Even charging the extra diagonal factor in (16) leaves \(10^{-5}-2\cdot10^{-6}-21\delta>10\delta\) before logarithms.
The remaining bounds save \(10\delta\), and final scaling costs \(O(nP^{0.1}\log P)\).
The [stage count and tail](../../claims/Yin_C_A2023_v1.md#concentration-at-the-first-stages) with the [last link size](../../claims/Yin_C_A1484_v1.md#effect-on-the-whole-list) then give (11).
Under \(Gr(3)\), [C2518 (2)](../../claims/Yin_C_A2518_v1.md#consequences-for-one-set-of-translations) discards \(O(D/u)\) distinguished inputs.
Among large orbits mostly in \(I\), low distinguished density costs at most \(2|I|P^{-1+3\delta}=o(D)\) more.
The remaining compatible fraction \(O(P^{-1+2\delta}\log L)\) is negligible at the claimed scale.
Targets outside \(I\) already satisfy the late row test, and at incompatible distinguished targets any overlap requires \(r>m/2\ge u\).
Exclusion thus holds for every automorphism with each counted target.
Multiplying the fraction \(cP^{-1+3\delta}\) by the orbit size gives at least \(cDP^{-1+2\delta}\) targets, and averaging over automorphisms gives at least \(cDP^{-1+3\delta}\) simultaneous transports after adjusting \(c\).
The quotient onto \(A/h^u A\) follows from the kernel inclusion, with no assertion of independence modulo \(M\).

### Literal multiplication, trace and source scope

For (12), recurrence of the cosets along the positive powers forces the initial coset to occur, giving finitely many cosets for the monoid and inverses by positive powers.
The [properties of \(V_*\)](../../claims/Yin_C_A0561_v1.md#statement) give the four-generator bound and preclude freeness by the finite permutation test.
The [ends theorem](../literature/Sta71/Yin_U001.md#ends) applies to the finitely generated torsion-free finite-index overgroup.
The [index argument](../../claims/Yin_C_A1621_v1.md#the-index-bound) applies directly with \(L=\Gamma\) and ambient group \(J\), giving \(d(\Gamma)\ge [J:\Gamma]+2\).

In (13), more than \(d_C\) readings in \(C\) force inequivalent starts even in the full graph.
The [essential piece argument](../../claims/Yin_C_A2518_v1.md#the-cost-of-passing-to-essential-pieces) gives multiplicity one in the [finite input estimate](../../claims/Yin_C_A2518_v1.md#an-estimate-for-a-finite-set-of-inputs), including the possible empty path.
For the lower bound the chance of hitting \(C\) is \(d_C/|O|\), and each other independent sample avoids the chosen row with probability \(1-b_O/|O|\).
The retained rows are distinct and the off-diagonal error \(O(Ne^{-P})\) is negligible at the cutoff \(e^{-P/2}\).
The circle law costs \(O(Ne^{-P/2})\) in summed trace, and the output cutoff costs at most \(\exp(-\theta L/3+o(L))\).
On the intersection the output to input norm ratio is at most \(2e^{P/2-\theta L/3}\le e^{-\theta L/4}\).
The component example uses the same sampling bound with \(b_O/d_C\le |I|/d_C\) for internal orbits.
Finally the finite coset expansion identifies the scalar extension to \(\mathcal N(B)\) with \(\mathcal N(\Lambda)\) before quotienting, where \(h^m\) is invertible.
Right exactness and associativity justify the vanishing after extension to \(\mathcal N(\Gamma)\).

The cited project inputs cover the uses checked here.
I used the recorded Stallings statements on ends and the generator bound through C1621, including its Grushko input at that scope.
I did not re-audit the original source proofs, the internal dependency chains of the cited claims or the reported exploratory search.
This finding concerns C2537 v1 alone and gives no completion review of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2537_v1.md#statement) | All hypotheses, module actions, overlap quantifiers, orbit estimates and additional conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2537_v1.md#argument) | Whole argument through (13) and scalar extension, including the direct mathematical inputs at their stated uses. |
