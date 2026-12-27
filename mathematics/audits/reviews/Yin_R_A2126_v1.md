---
author: Yin
---

# Long progressions in subgroup products and the two Hankel ranks

## Finding

At 2026-12-27T23:05 UTC I independently reviewed the full statement and argument of [C2157 v1, initial decision](../../claims/Yin_C_A2157_v1.md#decision-initial) for Yin.
I was a separate agent with no role in the proof's development.
I formed my mathematical findings from the fixed text, the two Task contracts and the necessary mathematical inputs before checking the selected dependency decisions and their review coverage.
I received no prior verdict or development discussion for this argument.

The proof is correct, including the entrywise choice of a row and a column, the common free abelian subgroup in the progression test and both ranks in (4).
The conclusion concerns the specified Fourier cover and tests.
It gives a sufficient condition for [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and identifies entries in the actual division closure in that setting.
It leaves the general witness equivalence of [A0003](../../tasks/Yin_T_A0003_v3.md#contract) open.

### Clearing and the coefficient array

The countable reduction retains the listed subgroups and the support of the projection by the direct sum on right cosets.
The smaller quotient embeds in \(Q\), so any witness there still satisfies the two inequalities of subgroups in \(Q\).
In C2056 the construction through (5) uses only (1) and the cover in either orientation.
In particular, an index outside \(I_{ab}\) contributes at most a polynomial to that entry on the common conull set.
The bounded summands give \(F\) in the smaller space \(M_n(V_w)\), and \(F-F^*\) evaluates to zero in the larger linear space where evaluation is injective.

For a fixed entry, a surviving mixed product needs an intermediate coordinate \(c\) in the definition of \(E_{ab}\).
The two multipliers clear precisely the required sides of the covered products, including any unmarked products in the same row or column.
All resulting linear terms are bounded and supported in finitely many two-sided translates of single subgroups and points.
The other exterior polynomials expand into finitely many unit translates.
For equal left and right subgroups of two translated products, (1) and infinitude give \(s=i,\ t=j,\ g^{-1}g'\in B_i,\ h'h^{-1}\in B_j\).
Hence both extra units belong to the respective factor rings and preserve boundedness.
This justifies grouping before taking any Fourier coefficients.

For fixed inner labels \(x,y\), all other factorizations arise once from \((xe,e^{-1}y)\) with \(e\in B_i\cap B_j\).
The inserted units are mutual inverses, so the common twist in C2052 (10), the group order and the exterior phases are nonzero scalar factors.
The averaged array therefore detects exactly the nonzero coefficients of the entire group of terms.
On a finite union of rows \(R\) and columns \(D\), the two truncations \(p_R\otimes I\) and \((I-p_R)\otimes p_D\) recover the tensor since point evaluations separate each finite span.
Every resulting product has a polynomial factor, giving membership in \(\mathcal W\) even after the exterior translations.

Otherwise some pair of lattice cosets still has no such finite cover.
The common basis phases on those cosets leave the zero set of the bilinear pairing unchanged.
For a linear exception \(gxyh\in rB_s t\), fixing \(y\) puts \(x\) in a right coset of \(g^{-1}rB_s r^{-1}g\).
An infinite intersection forces this subgroup to be \(B_i\).
Then \(y\in B_j\cap B_i g^{-1}r t h^{-1}\), which has at most \(|B_i\cap B_j|\) elements.
Inverting the entire condition gives the same bound on the exceptional \(x\)'s.
After these finite deletions the forbidden positions meet every line in a finite set.
C2058 (2) now supplies the simultaneous thick rectangle.
At each position some other grouped term must contribute to cancellation, since all the linear exceptions have been excluded.

### The two choices of moving variable

A competitor with the same right subgroup covers all \(y\) at any \(x\) it covers.
If these competitors cover cofinitely many \(x\) in \(E\), fix \(y\).
Then \(t=j\), the left subgroups differ, and \(V=yh(h')^{-1}\in B_j\), so \(V^{-1}B_iV\ne B_j\).
Otherwise there are infinitely many uncovered \(x\)'s.
For each remaining competitor, equality of the moving left subgroup with its left subgroup requires \(s=j\) and \(x\in B_i\cap g^{-1}g'B_j\), again a finite set.
One \(x\) avoids all of these sets.
Now \(V^{-1}B_jV\ne B_t\) follows exactly from the different right subgroups.
Both cases give finitely many tests satisfying both required inequalities.

A finite deletion preserves thickness by using more disjoint copies of a finite pattern than deleted points.
Absorbing the right representative \(b_0\) into \(V\) preserves the second conjugate since \(b_0\in B_k\).
For a fixed nonidentity \(v\in L_0\), the translates in \(L_0\) of consecutive powers of \(v\) thus admit the stated finite coloring.
In the local induction let \(x'\) be the focus in the next block.
For \(1\le l\le k\), \(x'-l(ab+d)\) is at the old offset \(x-ld\) in the block \(l\) spacings back, and \(x'-lab\) is at its focus.
The latter color differs from every old color or the earlier focus already completes a progression.
The first half leaves space for the next block, including the single-block case with spacing one.
Forcing all \(r\) colors contradicts the color of the final focus in the absence of a progression of length \(k+1\).

One test occurs for unbounded lengths, hence for every required length by restriction.
Its initial lattice point and the fixed \(v\) lie in \(L_0\), with the step free to vary.
The competing pair is unmarked, giving the contradiction.
Even starting with only the commuting witnesses in (2), one can fix \(p>0\) with \(v^p\in Y_k\) and select unbounded lengths with \(z=bz'\) in one left coset \(bY_k\).
Keeping every \(p\)-th term replaces \(U,v,z\) by \(Ub,v^p,z'\), preserving the two subgroup inequalities and giving the common lattice.

Thus every group of terms reduces to \(\mathcal W\) in the original multiplied equation.
Injectivity and cancellation of the formal units give \(F^2=F\) entrywise.
The original \(F\) remains in \(M_n(V_w)\), as needed for the full-measure conclusion of C2050 (3), also for trivial \(Z\).
Each nonzero abelian denominator is invertible on the affiliated level by the Haar-null zero set of the polynomial and the copies on right cosets.
The resulting entries belong to the division closure, and extension from the countable subgroup preserves the trace and the formal identities.

### Norms, incidences and ranks

For distinct indices the two differences are conjugates of nonzero powers of \(v\) in the indicated subgroups.
The finite intersections exclude membership in \(A\) and \(B\), respectively.
Thus the two conditional Grams of the scalar sum equal \(mI\), while cyclic Fourier transformation gives norm \(m\) in \(Q\).
Applying C2156 (6) to the lifted sum gives \(2\sqrt m\) as an upper bound.
Any fixed coloring bound \(D\) in \(Q\) would give \(m\le 2\sqrt{Dm}\) for every \(m\).
For \(\alpha_i=Uzv^{di}\), \(\beta_j=V^{-1}v^{-dj}\), the equality \(\alpha_i\beta_j^{-1}=w_{i+j}\in AB\) gives the incidence of \(A\alpha_i\) and \(B\beta_j\).
Distinct vertices on each side follow from the same exclusions.
The Hankel matrix in \(Q\) factors as a column \(S\) times a row \(T\) of unitaries, with \(S^*S=TT^*=mI\) on the single intermediate coordinate, so its rank is one.

In the amalgam, changing a factorization inserts mutually inverse elements of \(C\).
The \(m^2\) sites in the proof give \(XX^*=Y^*Y=I_m\), with exactly one nonzero route per entry in \(mXY\).
The only possible off-diagonal entries of \(P_1\) and \(P_2\) occur at distinct sums of indices in one row or one column, respectively.
Their coefficients have labels outside \(C\) by (7), giving both expectations \(I_{m^2}/m\).
For \(R=P_1,I-P_2\), the contraction \(RW\) satisfies
\[
  \mathrm t(|RW|^2)\le F_{RW}(\epsilon)+m^2\epsilon^2.
\]
The two left sides sum to \(\mathrm t(W)\) by the complementary expectations.
The supremum of the deficits lies between zero, using \(W=0\), and \(2m^2\epsilon^2\), uniformly in \(W\) for each fixed \(m\).
C2156 therefore gives zero lost rank, including at \(m=1\).
The trace is summed over coordinates, so the lifted rank is \(m\).

All the asserted relaxations enlarge the marked set.
A common vertex gives the row and column of that same index.
If a pairwise intersecting family lacks a common vertex, two different edges sharing a vertex and an edge missing it give a triangle.
This verifies the obstruction without claiming that the intersection condition rules it out.

### Source identification

I checked the five direct applications against the selected decisions and the scopes in [R2023](Yin_R_A2023_v1.md#review-bindings), [R2019](Yin_R_A2019_v1.md#review-bindings), [R2025](Yin_R_A2025_v1.md#review-bindings), [R2017](Yin_R_A2017_v1.md#review-bindings) and [R2125](Yin_R_A2125_v1.md#review-bindings).
I used that coverage for the underlying results without a new audit of their transitive sources.
The initial decision has no separate support row.
The local finite progression lemma lacks an attribution to van der Waerden's theorem.
I checked the matching finite statement for all positive \(k,r\) in [Landman, Robertson and Culver, *Some New Exact van der Waerden numbers*, arXiv:math/0507019v1, p. 1, opening paragraph of Section 1](https://arxiv.org/pdf/math/0507019v1#page=1).
Translating the interval and taking a subinterval of the stated length gives the version here.
This reference supplies attribution only.
The complete local induction supplies the proof, and I did not review the original publication of van der Waerden.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2157 v1 statement](../../claims/Yin_C_A2157_v1.md#statement) | All group and cover hypotheses, marking, entrywise criterion, trace, lift, division closure, spectral and incidence assertions and unordered obstructions. |
| [Finding](#finding) | [C2157 v1 argument](../../claims/Yin_C_A2157_v1.md#argument) | Whole argument including the translated products, exceptional positions, moving variable, finite progression induction, descent, scalar sums and full Hankel ranks. |
| [Finding](#finding) | [C2056 v1](../../claims/Yin_C_A2056_v1.md#decision-reviewed-two-ends) | Both cover orientations, fiber recovery (4), two-sided clearing (5), linear injectivity and truncation with exterior units. |
| [Finding](#finding) | [C2052 v1](../../claims/Yin_C_A2052_v1.md#decision-reviewed-projection-support) | Averaging (9)–(10) with twisted units and formal truncation on a finite union of rows and columns. |
| [Finding](#finding) | [C2058 v1](../../claims/Yin_C_A2058_v1.md#decision-reviewed-translated-boxes) | Common phases for bounded rational coefficients and (2) on fixed lattice cosets after finite deletions with a linewise finite forbidden set. |
| [Finding](#finding) | [C2050 v1](../../claims/Yin_C_A2050_v1.md#decision-reviewed-character-descent) | Twisted algebras and full-measure descent under (2)–(3) to the actual projection, formal selfadjoint lift and integer trace. |
| [Finding](#finding) | [C2156 v1](../../claims/Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Bound (6), the coloring of the amalgam and the limiting deficit formula for the stack of \(P_1,I-P_2\) over the matrix intersection algebra. |
