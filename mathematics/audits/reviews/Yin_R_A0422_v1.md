---
author: Yin
---

# Independent review of polynomial determinant loss per coordinate on one torsion-free group

## Torsion-free polynomial loss

I independently reviewed the [initial decision of C480](../../claims/Yin_C_A0480_v1.md#decision-initial) for Yin at 2026-12-13T18:19 UTC.
At commit `08b69717a6c1c00ee4d103a9e64662f6984893b9` the unfiltered Git blobs for C480 and [C479](../../claims/Yin_C_A0479_v1.md#decision-initial) were respectively `c53c66666671a6d88c9e252b4d25d6eb902798a9` and `9b687bf34cf088809ff45832ef8a2e3ce156e338`.
I worked in a separate agent context and took no part in either construction.
I received the fixed candidates, review scope and instructions without proposer dialogue, defenses or prior verdicts.
I first checked both arguments, the relevant part of C465, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the source inputs.
Only after forming my findings did I compare [R421](Yin_R_A0421_v1.md#modular-factorizations) and the applicable passages of R407, R420, R355 and R100, and consult R405 for format.
I relied on no earlier project proof verdict.
The later assessment of C479 leaves the inspected mathematics unchanged.

**The whole argument establishes C480 for every sufficiently large even \(N\).**
One finitely presented torsion-free group works for the entire family.
The inverse lies in the matrix algebra over \(\ell^1\), and the loss per coordinate rules out the stated logarithmic bound uniform in matrix size.
Both conclusions of C479 hold at all its indicated primes.
Only its \(1-s\) factorization enters C480.

### Verification of the modular input

I checked Mghirbi and Douglas, arXiv:2611.36189v1, pp. 5 and 9–13, including the proofs of Lemmas 4.1, 5.1 and 5.2.
In the notation of C479, \(cp\ge100\), \(Q/R^2=p^2\) and \(Q/R=p^7\) give all four strict bounds of Table 2 with \(R=p^5\).
The grid has at least \(cm\) points since the floor leaves at least \(Q/(20d)\) choices per coordinate.
Excluding the point being tested removes at most one possible mark, so \(\mu_z\ge(cm-1)/(2Q^{d-1})\ge cQ/4>8R^2\).
Independence gives variance at most the mean, hence low-degree probability at most \(4/\mu_z\) and probability at most \(64R/(cQ)<1/4\) of exceeding the initial exceptional allowance.
Even coincident geometric lines cause no problem since simple cycles prescribe directions at distinct marks.
The bound \(m^jQ^j/J^j\le Q^{2j}\) includes \(j=2\), so the probability of exceeding \(4gQ^g\) short cycles is at most \(1/4\).
The two tests can succeed simultaneously.
Deleting the labels on short cycles and including the affected points in \(E\) costs fractions at most \(4g^2/Q^3\le c/2\) and \(4g^2/Q^2\le1/(4R)\) of \(m\), respectively.
This proves (3), including existence by finite search.

For degree \(l\ge4R^2\), \(l-(R+1)v_l\) is a multiple of \(R\) at least \(2R^2-R+1\).
Thus the tips have the required local injectivity since each shift determines at most one opposite index and the partition gives at most one block per label at a point.
At an apex the shifted pair determines a unique triangle, so the complete bipartite link has minimum circuit length \(2\pi\).
A reduced path between distinct germs of one label projects to a return with no internal reversal.
Its shortest repeated-vertex segment is a cycle, so such paths and reduced tip circuits have length greater than \(100\theta>2\pi\) by (5.1) of the source.
The finite connected complex has the finite shapes and link conditions used for the proper \(\mathrm{CAT}(-1)\) universal cover.
A finite-order deck transformation would have a fixed point.
Reduced paths in a single label graph lift to geodesics, so the graph injects on fundamental groups.
From \(W_0\) the tree of row and column zero gives the based loops (5), with intermediate base paths canceling.

The triangle gives \(g_x=g_L^{-1}g_D\) in order, and shifted pairs enumerate the full rectangle.
This gives width two off \(E\) and the identity factor gives width \(R\) on \(E\), even at a point of degree zero.
The degree bound below \(Q-1\) kills all positive power sums by rescaling and the constant sum vanishes in characteristic \(p\).
Removing the mark therefore gives \(-E_{ii}\), verifying the sign in (6) over the group algebra.
The width is \(2m+(R-2)|E|\le5m/2\).
Left and right diagonal multiplication followed by restriction gives exactly (8), keeping at most \(m\) terms per entry.

For each \(i,x\), the free basis defines \(\chi_i\) and the second direct factor \(\langle x,s\rangle\) is abelian even when \(x=s\).
Twisting by \(\chi_i\) and by \(-\chi_i\) gives inverse automorphisms.
Each extension preserves the preceding group and fixes \(s\).
Only the diagonal changes in the corresponding block of (8), so the difference at \(u,u\) is \((1-x)e_{iuu}\).
Right multiplication by \(\Delta^{-1}\) gives (10) through \(2w\) coordinates.
The field representation commutes with group elements acting diagonally and multiplies both dimensions by twelve without enlarging entry supports.
Adding the ordered products \((1-x^{-1})(1-x)\) for \(a,b\) gives \(h\).
Thus \(r_h=2r_{1-s}=48w\le120m\), \(t\le12mR\) and \(t/r_h\ge c(R-1)/20\ge p^4\).
Only \(U_h\) doubles the entry bound, giving at most \(4tr_hm\le5760p^{3713}\le p^{3714}\) terms.
On each free subgroup coset the adjacency form has absolute bound \(3/\sqrt3+\sqrt3=2\sqrt3\) per unit squared norm from the parent and child weights, proving (2) by density.
In the Laurent comparison, augmentation forces divisibility of \(q(1)\) by every qualifying prime.
Infinitely many force \(q(1)=0\), and the interval vectors have image norm \(\sqrt{2/j}\) under \(1-s\), excluding a bounded inverse for any multiple.

### Relator matrix and common residues

In C465 the two relators give \((ba)^2(ab)^2=b a^{-1}b^2 a b=1\).
Thus the three squares commute and generate a normal subgroup with quotient of order at most four.
Their independent affine translations show that subgroup is free abelian of rank three.
The four linear parts distinguish the cosets, and the odd component along each nontrivial linear part's fixed axis makes squaring give a nonzero translation there.
This proves torsion-freeness.
The right suffixes of \(ba^2b^{-1}a^2\) give the first column of (4), with negative contribution \(-b^{-1}a^2\) in its second entry.
Interchanging \(a,b\) and the rows gives the second column.
Hence \(\varepsilon(W)=4I_2\), the total coefficient norm is at most \(4+2+2+4=12\) and the range lies in the kernel of \((a-1,b-1)\).
This kernel has dimension one by dense range of \(a-1\).
The first entry of \(W\) is injective since \(a,b^{-1}a^2\) have infinite order and \(1\pm z\) vanish only on null sets on their cyclic cosets.
The first column therefore attains rank one.

Returning to C480, finite sums of elementary tensors of range vectors are dense in the Hilbert space tensor product of the closed ranges.
The tensor range projection therefore has trace \(1^l\) by the product trace.
Thus \(S\) has nullity \(d-1\), augmentation \(16^lI_d\) and coefficient norm at most \(144^l\le d^8\).
The augmentation of \(y\) vanishes, and \(\|y\|_{\ell^1}\le d^5+d^8\) bounds the count of nonidentity coefficients in (2).
Each of their labels has infinite order.

The floor differences for \(\binom N{N/2}\) are zero or one at each prime power, giving
\(\log q\ge N\log2-\log(N+1)-\sqrt N\log N\ge N/2\) eventually.
Hence the prime set is nonempty and eventually every prime exceeds both \(2\) and the C479 threshold.
The new cyclic identifications are isomorphisms onto their images.
In both constructions I checked Diekert and Weiß, arXiv:1307.8297v3, pp. 22–25, Proposition 3.3, Corollary 3.9, Example 3.12 and Remark 3.13(ii).
Take the source letter inverse to the conjugating letter.
The preceding group embeds at each step.
If the minimum stable-letter length in a conjugacy class is positive, a pinch across the join of two minimizing copies would shorten a cyclic permutation.
Hence positive powers retain positive reduced length, so torsion would be conjugate into the torsion-free base.
There are finitely many steps with finitely generated associated subgroups for each chosen parameter, giving finite presentations.

Conjugating both factors gives \((1-g_\alpha)I_{t_p}\) without any centrality assumption in the extension.
Matching rows and columns after repetition preserves the diagonal on \(t\) coordinates.
Inserting the left factor in block row \(i_\alpha\) and the right in block column \(j_\alpha\) realizes the matrix unit in (2).
Concatenation adds these products.
Since \(t_p\ge p^4>N^2\), the ceiling costs at most \(2t/t_p\), giving \(b_p\le4d^8t/p^4\) and \(b\le4t/\sqrt N\).
The scalar \(q/p\) is a unit modulo \(p\).
After scaling and lifting, either factor has norm at most \(4d^8t p^{3715}\le48 N^{4956.5}\le N^{4960}\) eventually.
Modulo \(p\) the corresponding summand of \(qZ\) cancels \(y\otimes I_t\) and the rest vanish.
Squarefreeness gives integrality coefficient by coefficient.

### Inverse, determinant and dimension

For fixed \(N\), the bounds \(d^4/q\le F\le d^4+d^8<c\) give \(\|T\|\le1-d^4/(qc)<1\).
Each transversal transition adds a member of a fixed finite set to the \(3l\) integer coordinates.
Consequently Cauchy–Schwarz and the summed trace give
\(\|T^j\|_{\ell^1}\le d^{3/2}\sqrt{C_l}(1+j)^{3l/2}\rho^j\).
The series divided by \(c\) converges absolutely and telescopes on both sides to give \(F^{-1}\).
No uniform growth or inverse constant is needed.
Left and right elimination using \(-LP^{-1}\) and \(-P^{-1}R\) gives \(\operatorname{diag}(P,-F\otimes I_t)\), proving two-sided invertibility over \(\ell^1\).
The bounds \(t\le12N^{1241}\), \(d\le N^{1/16}\) and (3) give \(N^2<dt+b\le N^{1242}\) eventually.
Every integral row is nonzero.
The pivot costs at most \(Nb\), the two off-diagonal blocks at most \(2N^{4961}\), and submultiplicativity bounds the last block by \(N^{9921}+t(d^5+d^8)\).
This proves both norm inequalities.

The FK52 source unit gives multiplicativity for bounded invertibles by trace cyclicity along the positive invertible path and polar decomposition.
Multiplying the normalized logarithm by matrix size restores the summed trace.
Conjugacy to the inverse gives each shear logarithmic determinant zero.
All factors in the determinant calculation are invertible, so the omitted-zero convention agrees with the ordinary one.
The contribution from \(\ker S\) is \((d-1)(4\log d-\log q)\).
The remaining dimension one contributes between \(4\log d-\log q\) and \(\log(d^4+d^8)\).
The absolute value of \(-F\otimes I_t\) is \(F\otimes I_t\).
Hence \(\mathcal P(A_N)=t\,\mathcal P(F)+\sum_p b_p\log p\), with the sum at most \(b\log N\).
Thus after division by \(k_N\log q\) the leading term is \(-(d-1)t/k_N\to-1\), with error
\(O(\log d/\log q+1/d+b\log N/(k_N\log q))=o(1)\).
Eventually \(-\mathcal P(A_N)/k_N\ge(\log q)/2\ge N/4\ge\|A_N\|_{\ell^1}^{1/10000}/4\), whereas \(\log(2+\|A_N\|_{\ell^1})=O(\log N)\).

The stacked restriction of \(R,L^*\) to the kernel of \(S\otimes I_t\) has image with closure of dimension at most \(2b\).
Polar decomposition therefore leaves common nullity at least \((d-1)t-2b\), exceeding the required bound by at least \(t-3b+2b/d\ge0\) eventually.
On this space \(LP^{-1}R\) and its adjoint vanish, as do the respective upper components on embedding with first block zero.
Thus \(A_N\) and \(A_N^*\) act by \(-d^4/q\), giving the squared eigenvalue with reduced denominator \(q^2\) since \(d\) is a power of two and \(q\) is odd.

### Sources and limits

I checked Chiodo, arXiv:1107.1489v4, Theorem 3.9 on p. 6, for the group of C413.
Every \(G_N\) has a finite presentation and hence qualifies for the same \(U\).
Right cosets give copies of the original action, and the trace samples the identity coset, preserving all spectral dimensions and integrals.
Injective extension by zero preserves products, adjoints, coefficient norms and the summable inverse.

I found no missing substantive source input.
I accept the geometric conclusions at the checked hypotheses of the MD26b proofs, the HNN normal form and Chiodo's embedding at statement and applicability level, and the bounded product argument at the scope of the FK52 unit.
I did not re-audit the underlying general geometry, rewriting or embedding theorems, reopen the FK52 scan, inspect formalizations or run the finite search.
C478 supplied the prime pivot method only.
The example gives no fractional dimension or divergence for one matrix.
The sizes and norms grow, so this finding leaves fixed-size logarithmic bounds, arbitrary complexity bounds and completion of A0006 v2 outside its scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Loss](#torsion-free-polynomial-loss) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Loss](#torsion-free-polynomial-loss) | [C480 initial decision](../../claims/Yin_C_A0480_v1.md#decision-initial) | Fixed candidate and declared inputs at the revision above. |
| [Loss](#torsion-free-polynomial-loss) | [C480 statement](../../claims/Yin_C_A0480_v1.md#statement) | All quantifiers, (1), the summable inverse, reducing space, denominator and lower-bound implications. |
| [Loss](#torsion-free-polynomial-loss) | [C480 argument](../../claims/Yin_C_A0480_v1.md#argument) | Full proof through (2)–(5), elimination, determinant, common subspace and transfer. |
| [Loss](#torsion-free-polynomial-loss) | [C465 relator matrix](../../claims/Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) | Group presentation, affine action, torsion-freeness, rank, augmentation and norm in (4). |
| [Loss](#torsion-free-polynomial-loss) | [C479 initial decision](../../claims/Yin_C_A0479_v1.md#decision-initial) | Original dependency and support selection at the fixed input. |
| [Loss](#torsion-free-polynomial-loss) | [C479 statement](../../claims/Yin_C_A0479_v1.md#statement) | Both targets, quantitative bounds, group hypotheses and (2), including the exact central binomial used by C480. |
| [Loss](#torsion-free-polynomial-loss) | [C479 argument](../../claims/Yin_C_A0479_v1.md#argument) | Whole proof of (1)–(2), including (3)–(10), scalar restriction and Laurent comparison. |
| [Loss](#torsion-free-polynomial-loss) | [Geometry](../../literature/pdf/MD26b.pdf#page=13) | MD26b v1, Lemmas 5.1–5.2 at the verified parameters and link hypotheses. |
| [Loss](#torsion-free-polynomial-loss) | [Incidences and interpolation](../../literature/pdf/MD26b.pdf#page=10) | MD26b v1, §§4.1–4.4, pp. 9–12, counting and factorization identities. |
| [Loss](#torsion-free-polynomial-loss) | [Diagonal conjugation](../../literature/pdf/MD26b.pdf#page=5) | MD26b v1, (2.3)–(2.4), change of diagonal and common multipliers. |
| [Loss](#torsion-free-polynomial-loss) | [Tree estimate](../../claims/Yin_C_A0064_v1.md#the-row-map-and-its-kernel) | Absolute adjacency form on each free subgroup coset. |
| [Loss](#torsion-free-polynomial-loss) | [HNN extensions in C479](../../literature/pdf/DW13--arxiv-v3.pdf#page=22) | DW13 v3, pp. 22–25, base embeddings and reduced powers for the twists. |
| [Loss](#torsion-free-polynomial-loss) | [HNN extensions in C480](../../literature/pdf/DW13--arxiv-v3.pdf#page=24) | DW13 v3, Proposition 3.3, Corollary 3.9, Example 3.12 and Remark 3.13(ii) for the cyclic identifications. |
| [Loss](#torsion-free-polynomial-loss) | [Product rule](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded invertibles, shears and the summed trace. |
| [Loss](#torsion-free-polynomial-loss) | [Universal group](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Choice of a single finitely presented torsion-free group. |
| [Loss](#torsion-free-polynomial-loss) | [Embedding](../../literature/pdf/Chi14--arxiv-v4.pdf#page=6) | Chi14 v4, Theorem 3.9 for all the finitely presented groups constructed here. |
| [Loss](#torsion-free-polynomial-loss) | [C478 prime pivots](../../claims/Yin_C_A0478_v1.md#combining-the-congruences) | Matching repeated coordinates and divisibility at separate primes. |
