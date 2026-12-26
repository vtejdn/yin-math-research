---
author: Yin
---

# Independent review of rectangular ranks and positive singular logarithms

## Finding

At 2026-12-26T14:21 UTC I found the full statement and argument of [Yin_C_F0617_v1](../../claims/Yin_C_F0617_v1.md#statement) mathematically sound, with no outstanding proof obligation at this scope.
I reviewed the candidate dated 2026-12-26T14:17 for Yin as an isolated agent with no role in its development.
I inspected the fixed candidate, its listed inputs and the relevant Task scope without proposer discussion, prior findings or author defenses.
I checked the interfaces of the established Claims used below, without a new independent audit of their entire supporting chains.
The result concerns each fixed polynomial under the fixed laws and any coupling across sizes.
It supplies rank and singular value information for the pseudoinverse question in Axis B, leaving Brown measure convergence for expressions involving inverses outside this finding.

### Rectangular dimensions and equality of ranks

The chain for a word of length \(l\) gives the ordered middle product in the \((1,l-1)\) entry of \(Q_w^{-1}\), including the empty product for \(l=2\).
Thus \(BQ^{-1}C=D-P\).
The left and right shears in (4) have respective orders \(a=p+d\) and \(b=q+d\).
Absorbing \(\operatorname{diag}(I_p,Q)\) into the left factor gives the middle matrix \(P\oplus I_d\) and rank increment \(dN\).
The channel basis changes in (5) preserve these conclusions.

Testing zero and the whole domain bounds \(R\) by both \(b\) and \(a\).
Consequently \(C_0\) has shape \((a-e)\times c\) and \(B_0^*\) has shape \((b-c)\times e\), both tall or square.
For \(H\subseteq W^\perp\) the image dimension gained on enlarging \(W\) is exactly the dimension of the combined \(C_0\)-image of \(H\), by projection along \(\mathcal L(W)\).
For \(H\subseteq\mathcal L(W)\) the restriction of \(W\) used in the proof loses exactly the dimension of the combined \(B_0^*\)-image and loses at least \(\dim H\) in the joint image.
Both maximality arguments include the drift.

If a vector has a nonzero added coordinate \(z_\ell\), the separate coefficient units \(E_{i\ell}\) give all vectors \(z_\ell e_i\) as \(i\) ranges over the rows.
The enlarged square pencils therefore satisfy the even-size theorem, with zero new diagonals allowed.
Full column rank of the old columns depends only on the original samples, so both resulting probability-one events descend to the original coupling and can be intersected.
The identity blocks in (5) now give an injection through \(U\) and a surjection through \(V\) on the same eventual even sizes, including when either column test is empty.

At any Hermitian substitution, even if both factors lose rank, \(\operatorname{ran}(VV^*)=\operatorname{ran}V\) and \(\ker U^*=(\operatorname{ran}U)^\perp\).
This proves (6) without any invertibility requirement on that substitution.
The square linearization of \(S\) has order \(R+d'\) and gains just \(d'N\) in rank.
Its full rank on an even sample rules out a shrinking subspace by tensoring that subspace with the site space.
The auxiliary colors used in column completion do not occur in \(J\).

### Free rank and finite tests

In the [input conditions used by the rank limit](../../tasks/Yin_T_F0013_v2.md#input-model), the fixed-law off-diagonal Lindeberg average is a single vanishing second moment tail, and the diagonal truncated average is bounded by the raw diagonal second moment divided by \(N\).
The rank limit for \(P\) applies on the even subsequence.
The polar isometry identifies its free range dimension with the trace of the domain support of \(|P(s)|\), using unnormalized traces on both channel spaces.
Thus \(r=R-d\), and (7) proves the bound for all Hermitian inputs and identifies the odd minimum on precisely the admissible ones.
Size one gives \(k\le r\).
If \(r=0\) all evaluations vanish by the rank bound, and if \(R=0\) the pivot already forces \(d=0\).

In the finite dimension search, any excess in \(H\) over the joint image can be removed to improve the objective.
For minimizing dimensions the allowed pairs of unitary bases form a nonempty closed subset of a compact product, described by polynomial equalities in real and imaginary parts.
The graph of the lexicographically least pair is first-order definable, so its entries can remain quantified in subsequent tests with this graph imposed.
This avoids needing a numerical approximation to decide a zero coefficient.
For \(J\) of positive order \(m=R+d'\), the search for an even zero-diagonal witness of size \(h\) terminates by even regularity with the original upper laws.
The odd test then needs sizes only through \(1+2m^2h(8m^2h+1)\).
These are exact real parameter tests.

As a boundary check, take \(P=(x^2,0)\) with imaginary-axis upper entries and zero diagonal.
Every admissible odd input is skew-symmetric, and disjoint invertible two-site blocks with one isolated site attain nullity one for \(x^2\).
Here \(r=k=1\), while the limiting zero mass on the domain is one for this row and zero for its transpose.
This distinguishes the odd defect from the extra zeros contributed by the channel dimensions.

### Positive singular values

With \(j=\lceil l/3\rceil\) we have \(3(j-1)\le l-1\).
Hence the product index in (8) lies between \(1\) and \(t-j+1\), and each exterior factor has rank at least \(t\).
The comparison for \(l=1\) gives \(\|F^\dagger\|\le\|H^\dagger\|\|E\|\|G\|\), also true at rank zero.
For integer \(u\ge1\), convexity and at most three uses of each \(j\) bound the sum of negative log powers for \(F\) by \(3^u\) times the sum of the three corresponding bounds for \(H,E,G\) in the indicated signs.

The letter norm cutoff has failure probability \(O(N^{-3})\) by the squared Frobenius estimate.
For positive log powers the pathwise first singular moment bound suffices since \((\log^+ x)^u\le u^u\exp(-u)x\) for \(x>0\).
Pairing consecutive singular indices for sums and products preserves normalized bounds, since each factor has only \(O(N)\) indices and the additive log cost for a sum is at most \(\log 2\).
For \(J\) the [square pencil estimate](../../claims/Yin_C_F0610_v1.md#rank) bounds every fixed negative log power over positive singular values, with conversion from weight \(1/(mN)\) to \(1/N\) costing just \(m\).
Equal rank holds successively for \(J,S\oplus I_{d'}\), for \(S,L\), and for \(L,P\oplus I_d\).
Removing identity summands contributes no log powers and cannot increase the pseudoinverse norm.
Only finitely many summable norm and rank failures are combined in (2).

With weight \(1/N\) the mass at zero tends to \(q-r\).
After subtracting the zero atoms the weak limit on \([0,\infty)\) remains valid, and continuous cutoffs on \((0,\infty)\) pass each integer absolute log moment bound to the limit.
On \(|\log x|>T\ge1\), the test growth is bounded by \(2^v C_f T^{v-u}|\log x|^u\) for any integer \(u>v\).
This controls both ends uniformly and proves (3) on the single event of weak convergence, eventual ranks and countably many integer moment bounds.

### Source completeness

I found no missing source input at the reviewed scope.
The recorded GGOW20 Theorems 1.4 and 1.17 concern the homogeneous square comparison, with the rectangular affine proof given locally.
I accept Coste's October 2002 text, Theorem 2.6 and the elimination procedure in Theorem 1.9 and its following remark, at the recorded scope of real polynomial sign tests with coefficients treated as parameters.
I used the linked source records, including the [elimination details](../literature/Cos00/readme.md#elimination-with-rational-coefficients), without re-auditing the original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0617_v1.md#statement) | All hypotheses and conclusions (1)–(3), both parities, summable failures and common test event. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0617_v1.md#argument) | Whole argument from the word chains through the final truncation, including both rectangular orders. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_F0617_v1.md#factor) | Maximal deficiency, even witnesses and exact preservation of finite ranks. |
| [Finding](#finding) | [Finite decisions](../../claims/Yin_C_F0617_v1.md#test) | Identification of the free rank and both terminating tests. |
| [Finding](#finding) | [Singular bounds](../../claims/Yin_C_F0617_v1.md#tails) | Equal-rank transfer, polynomial bounds and all positive singular log powers. |
| [Finding](#finding) | [Fixed laws](../../claims/Yin_C_F0604_v1.md#statement) | Independence, scaling, moment and coupling hypotheses only. |
| [Finding](#finding) | [Odd test](../../claims/Yin_C_F0612_v1.md#statement) | Substitution spaces, witness existence and bound for the square pencil. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Relevance to singular denominators only. |
| [Finding](#finding) | [Word chains](../../claims/Yin_C_F0385_v15.md#linearization) | Ordered product, pivot inverse and polynomial elimination. |
| [Finding](#finding) | [GGOW20](../literature/GGOW20/Yin_U001.md#ggow20-u001) | Recorded square homogeneous attribution. |
| [Finding](#finding) | [Even sizes](../../claims/Yin_C_F0385_v17.md#statement) | Application to square completions and the zero-diagonal witness. |
| [Finding](#finding) | [Rank and weak convergence](../../claims/Yin_C_F0477_v1.md#arrays) | Fixed polynomial, domain singular law and unnormalized rank. |
| [Finding](#finding) | [Square pencil](../../claims/Yin_C_F0610_v1.md#statement) | Nullity, summable inverse bound and singular log tests for the nonshrunk linearization. |
| [Finding](#finding) | [Square moments](../../claims/Yin_C_F0610_v1.md#rank) | Finiteness of the normalized bounds needed in the first transfer. |
| [Finding](#finding) | [Real field](../literature/Cos00/readme.md#ordered-real-field) | Real quantification for subspaces and compact selection. |
| [Finding](#finding) | [Elimination](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective polynomial tests with exact parameters. |
| [Finding](#finding) | [Singular inequalities](../../claims/Yin_C_F0187_v32.md#triangular) | Decreasing singular indices for rectangular products and sums. |
| [Finding](#finding) | [Letter bounds](../../claims/Yin_C_F0393_v1.md#paths) | Almost sure first singular moment estimate under fixed laws. |
