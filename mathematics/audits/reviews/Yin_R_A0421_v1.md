---
author: Yin
---

# Independent review of polynomial bounds for modular matrix factorizations on torsion-free groups

## Modular factorizations

At 2026-12-13T18:14 UTC I independently reviewed the whole [initial candidate of C479](../../claims/Yin_C_A0479_v1.md#decision-initial) for Yin.
The decision is dated 2026-12-13T18:09 UTC and the unfiltered Git blob hash of the file was `9b687bf34cf088809ff45832ef8a2e3ce156e338`.
I worked in a separate agent context and took no part in the construction.
I received the fixed input, scope and instructions without development dialogue, defenses or prior verdicts.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), C64 and the original papers before consulting R405 for format and R100 for the earlier scope of the tree estimate.
I relied on no previous project proof verdict.

The argument establishes both (1) and (2) for every prime in the stated range.
For each such prime the two targets share one finitely presented torsion-free group, the indicated embedded direct product and the same outer dimension.
The group and dimensions may depend on the prime.
This finding covers the modular construction and the operator bounds.
Combining different primes in one integral matrix and estimating its determinant remain separate obligations.

### Incidences and geometry

I checked Mghirbi and Douglas, arXiv:2611.36189v1, §§4.1–4.4 and §§5.1–5.2, pp. 9–13, including the proofs of Lemmas 4.1, 5.1 and 5.2.
The original choice \(r=100/c\) is fixed.
For \(R=p^5\), the ratios \(Q/R^2=p^2\) and \(Q/R=p^7\) give the needed strict inequalities in Table 2 since \(cp\ge100\).
The floor in the grid size leaves at least \(Q/(20d)\) choices per coordinate.
Puncturing removes at most one possible mark at a given point, so the mean is at least \((cm-1)/(2Q^{d-1})\ge cQ/4>8R^2\).
The variance bound gives low-degree probability at most \(16/(cQ)\), hence probability at most \(64R/(cQ)<1/4\) of exceeding the allowed initial count.

Two different marks can initially choose the same line.
The cycle estimate still works because a simple cycle requires distinct marks, whose prescribed directions have joint probability \(J^{-j}\).
The count \(m^jQ^jJ^{-j}\le Q^{2j}\) includes four-cycles.
Summing and applying Markov's inequality gives failure probability at most \(1/4\) for the other test, so both succeed together.
Deleting every label on a short cycle costs at most \(4g^2/Q^3\) of \(m\) in labels and \(4g^2/Q^2\) of \(m\) in affected points.
These fractions are at most \(c/2\) and \(1/(4R)\) by \(Q>16Rg^2\) and \(R\ge100/c\).
All degrees outside the enlarged exceptional set are unchanged, and the finite search therefore succeeds.

For \(l\ge4R^2\), the congruence \(v_l\equiv l\bmod R\) makes \(u_l\) integral and \(l-(R+1)v_l\ge2R^2-R+1\).
Both rectangle sides thus have the size needed for local injectivity.
At each apex the shifted pair determines a unique triangle, giving minimum circuit length \(2\pi\).
At a tip the corresponding shift fixes at most one opposite index for a given label and leg.
For a fixed base edge and point the partition fixes at most one block and hence one incident leg.
Thus neither tip map folds consecutive edges of a reduced link path.
Since \(\cosh 3<11\), the angle in (5.1) of the source exceeds \(1/12\), and the girth gives length greater than \(2\pi\) for every reduced tip circuit.
The same estimate holds for paths between distinct germs of one label since their projections return to that label and a shortest repeated-vertex segment cannot be a backtrack.
Disconnected germs give infinite distance.

The triangles are embedded, unused edges are allowed and the connected complex has finitely many cells and shapes for each prime.
These are the hypotheses used in the source proofs for the proper \(\mathrm{CAT}(-1)\) universal cover.
A finite-order deck transformation would have a fixed point, so the fundamental group is torsion-free.
Reduced paths in a single label graph lift to geodesics by the germ separation.
Its fundamental group therefore injects, and the tree through row and column zero gives the loop \(x_{iu0}^{-1}x_{iuv}x_{i0v}^{-1}x_{i00}\) at \(W_0\).
Inserting the chosen base paths cancels the intermediate paths and gives exactly (5).

### The two factorizations

The based triangle relation gives \(g_x=g_L^{-1}g_D\) in this order.
The shifted coordinates still enumerate the whole rectangle, so the two outer products suffice at each ordinary point.
At exceptional points the identity factor uses \(R\) columns even for an empty incidence set.
All these factors have at most \(m\) terms per entry.
On an affine line the degree bound \(2d(|S|-1)<Q-1\) kills each positive power sum by rescaling, and \(Q=0\) kills the constant sum.
Removing the mark leaves \(-E_{ii}\) because the surviving marks are distinct grid points.
This checks the sign and every block of (6) directly in \(\mathbb F_Q[G]\), with central field coefficients.
The concatenation has width \(w=2m+(R-2)|E|\le5m/2\).
The row and column operations and restriction retain the free generators themselves in (8), before the extra subtraction in the source's reduction to (2.1).

In the embedded base product \(\langle x,s\rangle\) is abelian, also when \(x=s\).
The free basis makes \(\chi_i\) a homomorphism, so the two twists with opposite signs are inverse automorphisms of \(K_{i,x}\).
In Diekert and Weiß, arXiv:1307.8297v3, §§3.1–3.2, take the stable letter \(y=\gamma_{i,x}^{-1}\) in Example 3.12.
Corollary 3.9 preserves the preceding group at each step, regardless of intersections of the different associated subgroups.
Choose a reduced representative minimizing the number \(k\) of stable letters over the entire conjugacy class.
If \(k>0\), a pinch at a join requires opposite signs and would remove two letters in a cyclic permutation.
In this case each positive power \(j\) retains \(jk\) stable letters by Proposition 3.3 and Remark 3.13(ii).
Thus every element of finite order has \(k=0\) and is conjugate into the preceding group.
This proves the torsion assertion by induction from the torsion-free base.
Finite generation of each associated subgroup suffices for finitely many new relations, and all stable letters fix \(s\).

I checked the diagonal change against MD26b (2.1) on p. 4 and §2.1 on p. 5.
Each conjugation in (10) acts on its own block, where the diagonal difference is \((1-x)e_{iuu}\).
Right multiplication by \(\Delta^{-1}\) removes \(e_{iuu}\) without moving \(x\) past arbitrary entries.
Here a common diagonal entry need not be central for \(x=a,b\).
The two products concatenate through \(2w\) coordinates.
The diagonal multipliers in (10) preserve the term counts and the field representation expands each dimension by twelve without introducing new group labels in any entry.
The ordered products \((1-x^{-1})(1-x)\) for \(a,b\) add to \(h\).

Thus \(r_{1-s}=24w\ge1\), \(r_h=48w\le120m\) and \(t=12N(R-1)\le12mR\).
The ratio \(t/r_h\) is at least \(c(R-1)/20\ge5(1-p^{-5})p^4\).
Only \(U_h\) needs the doubled entry bound.
Even before collecting like terms the count is at most \(4tr_hm\le5760m^3R=5760p^{3713}\le p^{3714}\).

### Convolution and source limits

On each right coset of the embedded free group, an unoriented edge contributes two conjugate terms to the adjacency form.
The parent and child weights in C64 contribute \(3/\sqrt3+\sqrt3=2\sqrt3\) per vertex.
Taking absolute values bounds both signs, and density gives (2) with positive lower endpoint, hence the bounded inverse by functional calculus.
For the closing comparison, augmentation forces \(q(1)\equiv0\bmod p\) when the intermediate dimension is smaller than \(t\).
Infinitely many such primes force \(q(1)=0\) for a fixed integral Laurent polynomial.
The interval vectors have image norm \(\sqrt{2/j}\) under \(1-s\), which excludes bounded invertibility for every multiple of \(1-s\).

I found no missing substantive source input.
I accept the geometric conclusions at the checked hypotheses of the two MD26b proofs and the HNN normal form at the statement and applicability level in DW13.
I did not reprove the general metric geometry results cited in Lemma 5.1 or audit the general rewriting theorem in DW13.
The argument needs no assertion of diffuseness, malnormality or division-ring rank.
I did not inspect the Lean development or run an instance of the finite search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Modular factorizations](#modular-factorizations) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Modular factorizations](#modular-factorizations) | [Initial decision](../../claims/Yin_C_A0479_v1.md#decision-initial) | Fixed open candidate and its declared inputs at the revision identified above. |
| [Modular factorizations](#modular-factorizations) | [Statement](../../claims/Yin_C_A0479_v1.md#statement) | All primes in range, the common group and embedded subgroup, both simultaneous factorizations, dimensions, coefficient counts and the operator inequalities. |
| [Modular factorizations](#modular-factorizations) | [Argument](../../claims/Yin_C_A0479_v1.md#argument) | Whole argument through (3)–(10), scalar restriction, both targets, numerical estimates and the Laurent polynomial comparison. |
| [Modular factorizations](#modular-factorizations) | [Geometry](../../literature/pdf/MD26b.pdf#page=13) | MD26b v1, pp. 12–13, proofs of Lemmas 5.1–5.2 at the verified metric and link hypotheses for the new sizes. |
| [Modular factorizations](#modular-factorizations) | [HNN normal form](../../literature/pdf/DW13--arxiv-v3.pdf#page=22) | DW13 v3, pp. 20–25, Proposition 3.3, Corollary 3.9, Example 3.12 and Remark 3.13(ii) for each extension. |
| [Modular factorizations](#modular-factorizations) | [Incidence configuration and interpolation](../../literature/pdf/MD26b.pdf#page=10) | MD26b v1, §§4.1–4.4, pp. 9–12, sampling, triangle relations and interpolation before passing to ranks. |
| [Modular factorizations](#modular-factorizations) | [Diagonal change](../../literature/pdf/MD26b.pdf#page=5) | MD26b v1, (2.3)–(2.4), conjugation calculation and its adaptation to common multipliers. |
| [Modular factorizations](#modular-factorizations) | [Tree estimate](../../claims/Yin_C_A0064_v1.md#the-row-map-and-its-kernel) | Absolute adjacency form estimate for a free pair on the right cosets, independently recomputed. |
