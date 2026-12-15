---
author: Yin
---

# Independent review of extremal logarithmic loss for abelian character submatrices

## Finding

At 2026-12-15T20:32 UTC I independently reviewed for Yin the entire [C682 v1 candidate](../../claims/Yin_C_A0682_v1.md#decision-initial) dated 2026-12-15T20:20 UTC, unfiltered Git blob `fe51d6626c8cd7b5a464a7e33620b3c9c2e578c5`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the fixed input and scope without drafts, development discussion, author defenses or prior verdicts on the candidate.
I formed and reported my initial findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and the original source passages before consulting the earlier independent findings on those inputs.
I then checked the relevant bindings and reused the findings below only for their unchanged arguments and source coverage.

**The argument establishes the full statement.**
The extremum concerns the mean over the primitive central characters, with zero singular values omitted.
The determinant conclusions require one fixed expression throughout the family.
The argument exhibits no family violating the bounds, gives no torsion-free construction and leaves the individual and uniform questions of A0006 open.

### Minors and equality

Remove the real factor \(D^{-1/2}\) before taking conjugates.
The substitutions by units modulo \(q\) then give precisely the field conjugates and preserve the rank, including for a rectangular matrix.
The cyclotomic calculation in [C595](../../claims/Yin_C_A0595_v1.md#a-rational-idempotent-over-a-finite-p-group) uses [C592](../../claims/Yin_C_A0592_v1.md#finite-character-values-and-division) for the residue field and the power of the uniformizer generating \(pO_m\).
These facts give irreducibility over \(\mathbb Q_p\) and a valuation invariant under all unit substitutions, also for \(p=2,m=1\).
For \(r=m_i-v_p(j)>0\) the conjugates of \(\zeta_i^j\) run equally often through the primitive \(p^r\)-th roots.
The factors \(1-\zeta_i^{tj}\) have product \(p\) over one full set of distinct conjugates, giving valuation \(1/\varphi(p^r)\) and mean complex log modulus \(\log p/\varphi(p^r)\).

Every lower monomial in column \(y\) has exponents no larger than \(y_i\) in each coordinate, with at least one strict inequality.
The integral inverse of the resulting unitriangular change therefore expresses every original minor as an integral combination of transformed minors on the same rows.
For each nonzero transformed entry the count of multiples of \(p^s\) in its interval is at least the count in the initial interval of the same length.
Thus each transformed determinant term has valuation at least the sum of its column weights and hence at least the sum of the \(k\) smallest weights.
The norm of a nonzero unnormalized \(k\)-minor is a nonzero integer divisible by \(p\) to at least \(\varphi(q)\) times this last sum.
Taking logarithms of absolute values and dividing by \(\varphi(q)\) gives the required lower bound on the mean.
The norm of the exterior power of the normalized compression is the product of its \(k\) positive singular values by singular value decomposition.
It dominates the normalized minor and all the singular values are at most one, so negating the logarithms gives (1).
The empty product gives zero loss at rank zero.

Every strict coordinatewise decrease strictly lowers the weight, so any choice at the tie boundary gives a lower set.
All smaller monomials remain available in the restricted change of columns.
The triangular diagonal has precisely the initial intervals, with nonzero factors whose mean logarithms attain the lower bound.
This proves equality at every rank through \(D\).
In particular for \(V=C_p\) the weights are \(a/(p-1)\), giving \(k(p-k)\log p/(2p^2)\) after multiplication by \((1-1/p)/p\), as in [C672](../../claims/Yin_C_A0672_v1.md#statement).

### Size and binary counts

Collecting the coefficients of \(a_h\) in the floor sum gives \(p^h+h(p-1)p^{h-1}\) before normalization.
The maximum \(m\) follows by summing the \(m\) contributions \(\varphi(p^{m-h})p^h/\varphi(p^m)=1\).
Reflecting all digits sends \(w\) to \(b-w\), so the sum of positive deficits is half the sum of absolute deviations.
Adding a weight equal to \(b/2\) changes nothing.
The top digit contributes at least \(m^2(1-p^{-2})/12\ge m^2/16\) to variance, and the centered range gives the upper bound \(m^2/4\).
For each centered coordinate the fourth moment is at most four times the squared variance by these same bounds.
Independence gives coefficient six on each pairwise variance product, bounded by the coefficient eight in \(4\sigma^4\).
Hölder with exponents \(3/2,3\) gives \(\sigma^3\le\mathbb E|X|\sqrt{\mathbb E X^4}\), proving both constants in (2) together with Cauchy–Schwarz.

For bits the fourth moment is \((3d^2-2d)/16\), giving the strict bound (8) even at \(d=1\).
All subsets between \(y\) and \(x\) lie in \(S\) when \(y\subseteq x\in S\).
The binomial sums over these intervals give the inverse of \(Z\), and summing \((-2)^{|a|}\) over \(a\subseteq x\cap y\) gives the unnormalized Fourier entry.
The squared singular values of the \(2\times2\) factor are \((3\pm\sqrt5)/2\).
On all strings the tensor logarithms have the law of a sum of \(d\) independent signs times \(\log\lambda\).
The diagonal logarithms are \((d/2-|x|)\log 2\).
The two second moments thus give exactly the three contributions in (9) by submultiplicativity on exterior powers, compression and Cauchy–Schwarz.
If \(h\le D/4096\) logarithms reach \(\sqrt d/32\), their sum is at most \(2\sqrt{hDd}\le D\sqrt d/32\), including zero for an empty set.
The remaining sum is at most \(D\sqrt d/32\), contradicting (8) since \(H\) is invertible and contractive.

### Group realization and stability

The multiplier \(z^{-q/q_i}\) has order \(q_i\), so the prescribed commuting actions respect the orders of both sets of generators.
At a primitive central character \(t\), the label \(x_i\) uniquely specifies the eigenvalue of \(Z_i\) because \(t\) is a unit modulo \(q_i\).
The shift by \(a\) sends label \(x\) to \(x+a\) by the defining relation.
Sandwiching a nonidentity shift between two projections at zero gives zero, verifying the matrix unit products.
The shifts and all diagonals lie in their span and each diagonal unit has group trace \(1/(qD)\).
The proposed exchange respects the commutator since \(Z_i^{-1}X_iZ_i=z^{-q/q_i}X_i\), and surjectivity on this finite group gives an automorphism.
Both HNN maps act on actual product subgroups, and the preliminary amalgam uses two injections of the abelian base times \(L_0\).
Restriction to right cosets replicates the regular representation, preserving the trace at the identity, spectral laws and affiliated operations.

Translation acts on the Fourier columns of \(H_{-t}\) by multiplication by the required positive phases.
The product of projections thus has the indicated compression between isometries on its nonzero singular spaces.
The tensor factor \(E\) multiplies the positive singular measure by its summed trace \(\delta\).
Summing over \(t\) gives exactly \(\delta\varphi(q)/q\) times the mean loss divided by \(D\), proving (3).

For the variational bound the subspaces used are closed invariant subspaces.
Intersecting the low spectral space with the kernel of the difference loses at most \(r\) dimensions in the group trace.
The projection of this intersection to the other low space is injective by the strict norm inequality on its orthogonal complement.
Polar decomposition bounds its dimension, also at threshold zero.
Reversing the matrices and subtracting the two zero masses costs at most \(2r\) in the punctured count.
Changing the two factors separately gives \(r\le 2\delta/65536\), leaving at least \(\delta/8192-4\delta/65536=\delta/16384\) when \(\delta>0\).
The loss on that part is at least \(\sqrt d/32\) per unit mass, giving (4).
For \(\delta=0\) the required lower bound is zero.

### Fixed expressions and individual divergence

The central multipliers on the free basis preserve commutation with \(K\times L_0\) and changing their exponents to their negatives supplies the inverse map.
Orthogonality gives \(C^*C=eE\) and \(C^*vCv^{-1}=(e-Q+zQ)E\).
On every primitive summand \(1-z\) is invertible, so multiplying the difference on the left by its relative inverse gives \(QE\).
The two new conjugations need only two group labels even when their defining subgroups vary.
In particular the expression requires no separate formula for \(E\) or any list indexed by \(V\).

In the [C516 graph](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) the equations \(y=A^*w\), \(A^*(Ay-v)=0\) impose the initial support condition and prescribe the range projection of \(v\), also for a matrix gate on affiliated columns.
The fixed syntax determines the equations and the rational denominators cleared before adjoining the coordinate selector.
The stacked kernel lies in the equation kernel, so restriction retains its full zero mass and the comparison survives omission of zero.
The threshold \(t/\sqrt{1+t^2}\le t\) gives the required direction of the loss bound.
Padding by zeros preserves that loss, and the fixed size and coefficient sum bound the positive logarithmic integral uniformly.
By (2) and (3) the first test supplies at least \(\delta\sqrt B\log p/32\), and (4) supplies the second test.

Pass to the finitely generated marked subgroups by right cosets.
Unless one loss is already infinite, choose losses at least \(4^j\).
In [C448 (7)](../../claims/Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) the weights \(2^{-j-2}\) make the resulting sum infinite and the fixed scale costs only a finite constant.
The [unrestricted argument of C461](../../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) supplies the order-two projection and the embeddings allowing torsion.
For input size \(N\) and actual nullity \(a\), its supplement of nullity \(N-a\) makes the enlarged kernel have dimension \(N\).
The \(N\) free rows remove it and cost at most \(N\) dimensions from the enlarged low spectral space.
Taking the Gram matrix preserves at least the original positive counts up to \(t\le1\) since \(t^2\le t\).
This yields the asserted individual injective witness, possibly over a different finitely generated group, without a nullity jump assumption.

### Sources and limits

I found no outstanding substantive source or applicability issue at this scope.
I checked [Künzer and Weber, author version of 20 March 2001, Setup 3.13 and Proposition 3.15, pp. 20–21](../../literature/pdf/KW01--author.pdf#page=20).
For \(n=m\ge1\) the coefficient of \(a_h\) in their valuation is \((h+1)p^h-hp^{h-1}\), giving (7) after division by \(\varphi(p^m)\).
This identifies the cyclic elementary divisors, while the proof of the extremum uses its own minor estimates.
I checked [Ershov and Jaikin-Zapirain, arXiv v2, §4.1, p. 15](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=15) for the prime diagonal and shift model with \(x=Z_1,y=X_1\) and fixed index zero modulo \(p\), as in [R623](Yin_R_A0623_v1.md#sources-and-limits).
The argument for general \(V\) computes the matrix units directly.
I checked [Robinson, second edition, 6.4.1–2, pp. 186–187](../../literature/pdf/Rob96.pdf#page=203) and [Diekert and Weiß, arXiv v3, Corollary 3.9 and Example 3.12, pp. 23–24](../../literature/pdf/DW13--arxiv-v3.pdf#page=23) for the embedded factors, taking the inverse of the source stable letter for conjugation on the left.
I checked [Lück, 1 July 2002 manuscript, Definition 2.1 and Lemmas 2.2(2) and 2.3, pp. 73–74](../../literature/pdf/Luc02--book-manuscript.pdf#page=86) at nonnegative thresholds for the variational characterization used above.
I accept these established inputs at statement and applicability level and reuse the [JZ19 inspection](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses.
I did not re-audit the complete external proofs, assess novelty or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0682_v1.md#decision-initial) | Fixed input, selected dependencies and comparisons. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0682_v1.md#statement) | All ranks and row and column sets, mean extremum, binary count, arbitrary \(E,F\) under the stated hypotheses, fixed expressions and unrestricted implications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0682_v1.md#argument) | Whole proof of (1)–(9), including equality, trace, rank errors, both group extensions and the individual witness. |
| [Finding](#finding) | [C595](../../claims/Yin_C_A0595_v1.md#a-rational-idempotent-over-a-finite-p-group) | Cyclotomic valuation as in [R543](Yin_R_A0543_v1.md#rationality-and-consecutive-powers). |
| [Finding](#finding) | [C592](../../claims/Yin_C_A0592_v1.md#finite-character-values-and-division) | Uniformizer, separation and ramification as in [R540](Yin_R_A0540_v1.md#division-and-restriction). |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | HNN vertex injection as in [R304 v3](Yin_R_A0304_v3.md#compatible-hnn-finding). |
| [Finding](#finding) | [DW13](../../literature/pdf/DW13--arxiv-v3.pdf#page=23) | Corollary 3.9 and Example 3.12 for both subgroup automorphisms. |
| [Finding](#finding) | [Rob96](../../literature/pdf/Rob96.pdf#page=203) | Normal form and injections of factors for the preliminary amalgam. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Fixed integral graph, selector and omitted-zero comparison as in [R459](Yin_R_A0459_v1.md#finding). |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Support projections and relative inverse identities for affiliated matrices. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | Weighted interval bound (7) and finite scale cost as in [R390](Yin_R_A0390_v1.md#injective-determinants). |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Torsion allowed, interval construction and exact matching for the injective Gram matrix as in [R403](Yin_R_A0403_v1.md#uniform-nullities). |
| [Finding](#finding) | [KW01](../../literature/pdf/KW01--author.pdf#page=21) | Attribution and normalization of the cyclic elementary divisors. |
| [Finding](#finding) | [EJZ10](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=15) | Prime diagonal and shift representation for a nontrivial central character. |
| [Finding](#finding) | [Luc02](../../literature/pdf/Luc02--book-manuscript.pdf#page=86) | Variational characterization on invariant subspaces, including zero and atoms. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#representing-the-coordinates-and-the-diagonal-operations) | Binary matrix units and the trace factor as in [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding). |
| [Finding](#finding) | [C616](../../claims/Yin_C_A0616_v1.md#selecting-one-summand-in-each-column) | Free labels and the central sign automorphism as in [R566](Yin_R_A0566_v1.md#finding). |
| [Finding](#finding) | [C672](../../claims/Yin_C_A0672_v1.md#statement) | Prime interval and final transfer as in [R623](Yin_R_A0623_v1.md#finding). |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Regular sum trace, omitted-zero convention and scope of the conditional implications. |
