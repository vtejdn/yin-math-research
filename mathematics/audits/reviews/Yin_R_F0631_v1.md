---
author: Yin
---

# Successive inverse tests and the obstruction from two equivalent factors

## Finding

On 2026-12-26T15:34 UTC an isolated Codex reviewer for Yin checked the full [candidate](../../claims/Yin_C_F0627_v1.md#decision-successive-candidate) dated 2026-12-26T15:27.
The reviewer had no part in development and received the fixed statement and proof, the specified inputs and the review instructions without prior findings or proposer discussion.
I find the comparison, the equivalence and the repeated-factor obstruction proved at their stated scopes.
I found no mathematical gap requiring repair.
I checked the cited project results at the interfaces below, taking them as established inputs without reauditing their entire proofs or their underlying literature.
I found no additional substantive external premise in the new argument.
This finding leaves open whether the centered sum vanishes in general and gives no completion verdict for the rational convergence problem.

### Balanced minors and the logarithmic tails

The nullity is sublinear by weak singular convergence and absence of an atom at zero for the free denominator.
On the missing subspaces the inverse of the filling is \(F_0^*\), and on \(L^\perp\) it is \(Q^\dagger\).
The off-diagonal projections therefore give exactly the claimed Schur complement.
The extra inverse term with range in \(K\) disappears in the initial compressed tests because the channel changes preserve the copies of \(E\).
The determinant of \(N_z\) is nonzero over the field by the characteristic leading coefficient even when the unfilled pencil has zero determinant there.

In the matrix \(B_0\), an entry between unexceptional axes can occur only above the block diagonal or within a constant diagonal block.
Indeed the terms involving \(\pi_K,\pi_L,F_0\) vanish between the copies of \(E^\perp\), and subtraction removes the free diagonal blocks.
The sum of column index minus row index in block coordinates is zero for each permutation term because the omitted counts match block by block.
At most \(2u\) entries touch exceptional axes, covering every negative step, so the positive steps number at most \(2u(b-1)\).
Thus at most \(d=2bu\) entries can involve the level, and the same bound applies to each of the retained free row and free column counts.
This works even when the constant blocks are singular.
For each retained size profile the minor vector transforms unitarily by exterior powers under the free basis changes.
The expansion of \(\det A^{(0)}\) guarantees a nonzero vector, and in the original fixed bases its degree is \(O(d)\).
The exponential estimate gives a centered log norm of order \(O(d+1)\) in every fixed disk power, uniformly over sheets.

For block \(i\) the extra codimension inside the ordinary sites is \(c_i=u_i-p_i|T|\).
With the full ordinary output retained, domain restriction cannot lower a singular value at a fixed index in increasing order.
After output compression the singular value at index \(j>c_i\) is still at least the original one at \(j-c_i\), by intersecting the small singular subspace with the kernel of the removed output.
For \(j>l_i\) this puts the comparison strictly above the ordinary logarithmic cutoff.
The ordinary estimate uses zero correction, so the prescribed spaces need no independence from the array entries.
For the other tail the half-power estimate applies to the inputs with diagonals erased.
The ordinary diagonals have norm at most one, and deleting the leading \(j\) singular directions in each of finitely many inputs costs rank \(O(j)\) in a block.
Bounded coefficients on regular compact sets then give the positive log tail uniformly.
These excess bounds make any sublinear selection of the indicated logs contribute \(o(n)\).
Deleting the prescribed directions and \(l_i\) further indices costs \(o(n)\) in the clipped singular sums.
Fubini for the fixed-level weak limit, followed by removal of the clips, proves (4) in area measure with the multiplicity \(p_i\).
No integral estimate on the excluded levels is needed here.

### Recovering a large minor and testing it with Gaussians

The support bound leaves only \(\exp(o(n))\) potentially nonzero minors in \(B_*\).
In the forward expansion for (5) at most \(d+\sum_i r_i\) diagonal indices are missed.
The negative tail on \(H\) and positive tail off \(H\) bound the product from above as claimed.
Conversely the expansion with negative diagonal in a large \(B_0\) minor uses at most \(d\) factors, with total positive log \(o(n)\).
It leaves an \(A^{(0)}\) minor with at most \(d\) free axes per side and modulus at least \(B_*\exp(-o(n))\).
Avoiding both its row and column indices discards at most \(2d\) members of \(H\).
Of the \(a\) newly paired indices at least \(a-d\) must be used diagonally in every surviving expansion term.
Hence \(x^{-(a-d)}P(x)\) is a polynomial of degree at most \(d\) whose coefficient of \(x^d\) is the desired product up to sign.
Computing the same coefficient in powers of \(x-1\) deletes at most \(d\) further pairs.
Every resulting minor is balanced, with omissions bounded even in total by
\[
       \sum_i l_i+3d\le u+h+6bu\le 10(b+1)(u+h+1).
\]
The binomial counts and the absolute Taylor coefficients of \(x^{-(a-d)}\) at one through order \(d\) are at most \(\exp(o(n))\) since \(d=o(n)\) and \(a=O(n)\).
This controls cancellation, including \(d=0\).
For a nonempty list \(a\) is of order \(n\) eventually, and for the empty list the original determinant is the only minor needed.

Condition on the initial data including the spaces, fixed coordinates and widths.
In the determinant after the additions, column phases select the rank-one summands and row phases on the two sides force precisely the omitted sets.
Multilinearity and alternation leave the complementary minor times the two square determinants per block, since repeated rank-one directions contribute zero.
Each phase enters with degree at most one.
Integrating the scalar negative-power estimate one variable at a time therefore costs at most \(C_\alpha^{3\sum_i r_i}\).
The two independent Gaussian minors of order \(a_i\) cost together at most \(C_\alpha^{2a_i}(n^{a_i}/a_i!)^\alpha\) by the conditional gamma residuals.
This includes empty minors.
Keeping the factorial allows \(r_i/n\) to tend to zero arbitrarily slowly.
For \(r_i\le n\), the logarithmic loss including Markov's inequality is
\[
     O\left(\log n+\sum_{i:r_i>0} r_i\log(en/r_i)\right)=o(n)
\]
along the specified paths, with failure \(O(n^{-12})\).
The net estimate and expansion in minors give the upper bound at this scale.
For the ratio, condition also on the earlier additions and rotate the fresh factors into the two singular bases.
The principal minor expansion selects the maximizing prefix of length at most \(r_i\), giving exactly \(e^{J_{r_i}(Z_i)}\) in place of the complementary minor modulus.
The empty prefix covers the case of no singular value above one.
The matching upper bound follows from the trace bound on each exterior power with multiplicity \(\binom{r_i}{a}\).

### Assembly and centering

Setting the additions to zero verifies the polynomial nonvanishing test for every partial determinant.
The levelwise rotations for the estimates do not change the fixed coordinates of the actual additions.
Integration over a disk and the finite sheets, followed by Markov at area \(n^{-2}\), gives summable failure even with the restriction to widths at most \(n\).
This restriction holds eventually, and no independence across sizes enters.
The finite basis contribution is \(-\beta\) after division by \(n\).
The free identity has \(+\beta\) on the side of the block sum, so subtraction gives precisely the displayed \(a_n\), including the negative sign of the constant-block sum.

The partial matrices have bounded entry degree in fixed generators, and the inverse compressions are level-independent maps in the changed coordinates.
The normalized characteristic log and each normalized inverse sum thus have the centered exponential bounds.
Hölder gives one fixed exponent for their sum.
After subtracting \(a_n\), convergence in measure on one disk to the almost everywhere finite limit bounds the remaining centering constants.
The uniform moment bounds then upgrade the comparison to all finite local powers with the maximum over sheets, using integer disks and powers for simultaneity.
The normalized characteristic log equals \(mU_{\mu_n}\) for the eigenvalue probability \(\mu_n\).
Under weak convergence the centered kernel argument gives local convergence of the potential difference to zero after subtracting its disk mean.
Equation (2) then gives vanishing oscillation of the sum of inverse logarithms after division by \(n\).
Conversely vanishing oscillation on one sheet gives the same centered potential limit, whose distributional Laplacian yields vague convergence to the probability \(\mu\), hence weak convergence.
The latter event concerns the original arrays alone.

### Two copies and the order of the quantifiers

The rare strict uppers have variance \(n^5n^{-6}=1/n\), with total normalized tail at most \(k/n\), and the diagonal spike costs at most \(k/n\) in the truncated condition.
Summability of the exceptional edge probabilities and absolute continuity on the remaining blocks give the claimed kernels eventually.
The free output is \(I_2\otimes s_5\), and the square-zero channel term in (7) leaves two copies of the eigenvalues of \(A\).

In denominator-first coordinates the identity in the coefficient span identifies the input and output flags.
The coordinate projections split each common space into constant axes and active directions.
A quotient gaining a constant axis has a common invariant line, and a quotient gaining only active directions has scalar actions.
Strict expansion therefore forces one-dimensional quotients, with two copies of \(A-z\).
For the first tested copy, \(\rho\) annihilates the preceding space and pairs nontrivially with \(\xi\).
The constant supports are disjoint, so \(\rho_A\xi_A\ne0\).
Each later constant axis forces \(v_j\xi_A=0\), leaving at most one such axis.
The two factors in (8) each exclude at most one of the three lines.
This selects a deterministic residue class and a regular disk for the fixed flag and order.
On \(S^\perp\) the missing source term vanishes, and the later row contributes only through the square-zero correction, giving the sign and factor \(W_j^{-1}W_4\) in (9).
Removing \(W_j^{-1}S\) at output removes the spike from this factor alone.

The chain construction gives a nonsingular Cauchy matrix on each chain for distinct levels and also for their conjugates.
Thus the base quantile \(L_n\) and the spike can be fixed before the flag.
The change of disk costs \(\exp(O(d))\) against the failure \(e^{-n^2}\).
For the additional determinant the constant term has modulus at least \(e^{-L_n-O(n)}\).
The radius estimate conditions on the direction and the other colors, leaving the radius law intact.
On the truncated interval the union of the root exceptions has length at most \(4Nn^2e^{-n^3}\), enough against the stated density bound.
Intersecting afterwards with the norm event gives a log loss at most \(L_n+O(n)+n^4+3(N-1)L_n<n^2L_n\) for large \(n\).
This proves (10) with summable failure even after the conditional Markov step.

Write \(\epsilon_n\) for the conditional failure probability in (10), tending to zero almost surely.
The direct sum of the bad right singular spaces cannot have dimension above \(\dim X\) on (10), since a unit vector killing the \(X\) component would have image norm at most \(\sqrt d\,\gamma_n=\delta_n/2\).
Consequently the relative area where the combined bad count exceeds \(k/2\) is at most
\[
        2(\dim X+\dim Y)/N+4\epsilon_n .
\]
Here \(X,Y\) include the extra discarded directions, and \(N=dk\sim n\).
This deterministic bound permits every level-independent sublinear pair on the same event for each fixed flag and order.
The exceptional levels may depend on the pair.
On the remaining levels restrict the adjoint of the second projected matrix to its right singular space for values at least \(\gamma_n\).
Requiring the image to lie in the corresponding right singular space of the first matrix costs at most the first bad count in dimension.
The product therefore has at least \(\lfloor k/2\rfloor\) singular values at least \(\gamma_n^2\).
The spike times this bound dominates both the remainder and \(e^n\).
Since \(E\) contains \(S\) eventually, (1) gives \(r_i\ge k\), proving the divergence above every fixed logarithmic cutoff.
This excludes the indicated uncentered extension only.
It gives no common event over sample-dependent flags and no claim that any individual centered term must vanish.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0627_v1.md#statement) | All hypotheses, comparison (2), finite local powers, oscillation equivalence and repeated-factor assertion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0627_v1.md#argument) | Whole comparison proof from admissible minors through interpolation, conditional Gaussian tests and assembly. |
| [Finding](#finding) | [Repeated factors](../../claims/Yin_C_F0627_v1.md#repetition) | Full example through (7)–(10), simultaneous projections and divergence. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Normalization and all-size pseudoinverse question only. |
| [Finding](#finding) | [Middle criterion](../../claims/Yin_C_F0621_v1.md#statement) | Prior full-inverse comparison and scope. |
| [Finding](#finding) | [Middle inverse](../../claims/Yin_C_F0621_v1.md#border) | Filling, Schur complement and missing inverse term. |
| [Finding](#finding) | [Single strict numerator](../../claims/Yin_C_F0623_v1.md#statement) | Hypotheses and uncentered estimate (2) being tested for extension. |
| [Finding](#finding) | [Array law](../../claims/Yin_C_F0592_v1.md#statement) | Independence, tail hypotheses and the polynomial limit for the fifth color. |
| [Finding](#finding) | [Flag assembly](../../claims/Yin_C_F0592_v1.md#assembly) | Strict blocks, basis changes and channel weights in (5). |
| [Finding](#finding) | [Rank limit](../../claims/Yin_C_F0477_v1.md#arrays) | Nullity of the free-injective affine denominator at finite sizes. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Common site preparation and bounded retained diagonals. |
| [Finding](#finding) | [Ordinary tails](../../claims/Yin_C_F0502_v1.md#statement) | Equations (2)–(3) with zero correction and the index shift under compression. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_F0510_v1.md#centering) | Disk means, kernel convergence and the Laplacian converse. |
| [Finding](#finding) | [Exponential bounds](../../claims/Yin_C_F0506_v1.md#statement) | Minor vector of sublinear degree and compressed inverse and determinant bounds. |
| [Finding](#finding) | [Local powers](../../claims/Yin_C_F0506_v1.md#limit) | Passage from area convergence to every finite disk power. |
| [Finding](#finding) | [Positive tails](../../claims/Yin_C_F0393_v1.md#paths) | Half-power estimate with diagonals erased. |
| [Finding](#finding) | [Singular limits](../../claims/Yin_C_F0397_v1.md#weak) | Fixed-level polynomial comparison before rank deletions. |
| [Finding](#finding) | [Free identity](../../claims/Yin_C_F0418_v6.md#generic) | Normalized free logs, finiteness and affiliated Schur identity. |
| [Finding](#finding) | [Algebraic levels](../../claims/Yin_C_F0423_v1.md#curve) | Finitely many zeros and choice of a regular disk. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Definition (1) for the diagonal quotients. |
