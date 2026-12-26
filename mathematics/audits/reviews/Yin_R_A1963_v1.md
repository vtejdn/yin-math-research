---
author: Yin
---

# Small acting algebras for two tracial representations

## Finding

At 2026-12-26T19:21 UTC I completed an independent mathematical review for Yin of the entire statement and argument selected in [C1996 v1, initial decision](../../claims/Yin_C_A1996_v1.md#decision-initial), including the consequences for kernels and lists.
I was an isolated reviewing agent with no part in developing the proof.
I formed my findings from the fixed mathematics, the relevant [Task contract](../../tasks/Yin_T_A0003_v3.md#contract) and the mathematical inputs before checking the selected decisions and review coverage of the dependencies.
I received no prior verdict on this proof or development discussion.

**The argument proves (1)–(3) and all the stated consequences.**
The common quotient bound controls the algebra acting on the selected modules.
It leaves their multiplicities unrestricted and gives no bound on list length or decision on deletion in the Task.

### Opposite actions and maximization

Suppressing tensor units, commutation of the two legs gives
\[
 y(ab)q_0=y(a)y(b)q_0=y(a)x(b)q_0=x(b)y(a)q_0=x(b)x(a)q_0=x(ab)q_0 .
\]
This proves sufficiency of generators, and adjoining an identity adds a zero equation.
The transposed opposite matrix acts by right multiplication on the array, without complex conjugation.
For \(P=\pi^{\rm op}\), invariance translates to \(\pi X(a)(1-\pi)=0\), so the map \(v\mapsto\pi v\) intertwines the original action with its compression.
On the other side \(S\) gives the inclusion of an invariant summand.
Thus the kernel on these two summands is the meet with \(S\otimes P\), and summing all matrix diagonal traces multiplies its state trace by \(de\), even on proper corners.
The relative inverse identities give the initial and final projections for affiliated matrices, so all these equations and rank comparisons hold on affiliated columns.

The kernel and range tests for joins and meets preserve invariance for each affiliated coefficient separately.
Annihilators intersect on joins and their sum annihilates the meet, giving submodularity of their finite codimensions.
In an increasing net the scalar relations on a fixed finite list decrease to the relations on the join and attain their minimal dimension at some index.
For a decreasing net the codimension at the meet can only drop.
These facts give the required lower semicontinuity of the deficits along monotone nets, including infinite codimension.
For (4) the tensor restrictions impose one condition on each leg, so their meet is the restriction for the componentwise meet.
The projection dimension formula gives supermodularity and bounds the change in the meet trace for nested restrictions by the change in their product trace.
Finite joins of approximate maximizers cost at most the sum of their deficits.
With deficits bounded by \(2^{-j}\), the tail join from \(n\) costs at most \(2^{1-n}\), and the meet of the decreasing tail joins therefore maximizes.
The join of all maximizers still maximizes.

Comparison with zero gives \(b_z(R)\le m\) in (1).
For \(0\ne v\in D\) the identity of the corner gives \(r=\dim vD\ge1\).
The common kernel \(T\) of a basis of \(vD\) is invariant by right ideal closure, and restriction to \(T\) kills this whole ideal.
Consequently \(r\,\operatorname{rk}(v)\ge\tau_{\rm side}(R-T)\ge r/m\) by subadditivity of column rank and maximality.
Passing back from the opposite corner preserves rank by equality of the two support traces.

### Enlarged tests and separation

The Bernoulli shift preserves the joint moments with the original factor by freeness.
In the orthogonal complement of the original trace space, two reduced words with centered cylinder letters have zero shifted inner product eventually.
Either their patterns differ or a matching pair of cylinder letters has disjoint coordinate sets and zero covariance.
Density and unitarity extend this to weak convergence to zero on the complement, so the fixed algebra equals the original one by the trace expectation.
Each separate shift fixes the original \(q_0\) and hence the largest maximizing pair in the enlarged problem.
Normal inclusion preserves the original meets and extends to affiliated operations by spectral truncation and relative inverses.

Replacing the pair by the least two supporting projections of \(q\) preserves the meet and cannot increase the penalties, even when one weight is zero.
The kernel of \((1-P)x(a)\) supports \(q\) on the second leg by the intertwining identity, proving invariance by minimality.
The first leg works identically, and vanishing on either side of (5) forces vanishing on the other selected summand.
This also covers \(q=0\), with both least supports zero.
For \(L\le P\) in the enlargement the kernel inside \(q\) of \(1\otimes L\) is exactly \(q(P-L,S)\).
Subtracting the two objective values gives (6).
Testing the initial supports of the two actions bounds the common rank below by \(\max(\alpha r_x,\beta r_y)\), while the intersection of their final supports on separate legs has trace \(r_xr_y\).
For nonzero actions division gives \(r_y\ge\alpha\) and \(r_x\ge\beta\).

For centered \(b\) the word decomposition gives \(FbF=0\) and \((1-F)p(1-F)=t(1-F)\).
Thus both \((1-F)p\) and its adjoint have norm \(\sqrt t\), proving (7) for arbitrary centered bounded \(b\).
Left multiplication by \(c\) preserves independence by its affiliated inverse and yields bounded \(b_i\) since \(\sum_i b_i b_i^*\le1\).
Faithfulness makes the scalar Gram matrix strictly positive.
For any fixed finite list the matrix norm of the compressed centered errors is at most \(k\) times the largest entry norm, hence less than the smallest Gram eigenvalue for sufficiently small \(t>0\).
Therefore \(ZZ^*\) has full support on the \(k\) copies of \(p\).
The summed output trace gives \(\tau_{\mathcal B}(L)=kt\) on the input, with \(L\le P\) because \(ZP=Z\).

The relative inverse of \(Z\) makes the lower rank estimate \(\alpha kt\) applicable to \((1\otimes Z)q\).
By (5) each entry factors through the **same** right factor \(((S-T)\otimes p)(1\otimes pc)q\), since \(y_S(a_i)T=0\).
Thus the upper bound is \(t\tau_{\mathcal C}(S-T)\) for the entire column.
Cancellation proves (8) without any uniform choice of \(t\).
For \(\alpha>0\), testing \(T=0\) bounds the common image dimension by \(1/\alpha\).
Lifting a basis of the kernel of restriction to invariant \(T\) then proves (9), with the zero-dimensional case immediate.
At \(\alpha=1/m\), comparison with \(S\wedge S_m\) and supermodularity force \(S\le S_m\).
The opposite action has the same restriction and annihilator properties, giving \(P\le P_m\) at \(\beta=1/m\).
The three weight choices in (4) now give exactly (2) by comparison with the full pair.
With both weights positive and equal to \(1/m\), the product trace bound gives each size estimate separately.
For the coordinate example of C1991, at most \(m\) of \(2m\) coordinates survive on both sides, losing at least \(mL^2/(2mL)^2=1/(4m)\) in normalized dimension.

### Kernels, lists and graph coordinates

The objective comparison with the meet persists as \(1/m\) decreases because the image dimension is monotone.
Supermodularity gives increasing choices, and comparison with the join with any finite-image \(T\) costs at most \(b_z(T)/m\) in trace.
Normality and faithfulness give the asserted join of these projections and, using (2), the exact join \(q_0\).

In the subspace selection, adjoining a space of degree at least \(l^r\) costs at most \(r\) dimensions and leaves at least \(l^r\) neighbors of dimension at most \(r-1\) modulo the new sum.
Otherwise each greedy choice removes at most \(l^r\) indices.
Starting at \(r=2m\) gives the threshold \(l^{2m+1}\) and total cost at most \(m(2m+1)\).
The finite-dimensional sum \(W\) has annihilator of codimension \(\dim W\) by independence of a basis of functionals.
Each scalar functional of the common action on \(q_{ij}\) pulls back into both \(L_i\) and \(L_j\), so the action vanishes on \(I\) for distinct retained indices.
The common kernels of \(I\) are invariant by two-sidedness and retain these entire off-diagonal projections.
For the alternative rank guarantee, the least supports from each pair lie under these cuts.
For each retained \(i\ne j\), the tensor product of the target and source joins dominates \(S_{ij}\otimes P_{ij}\).
Taking the meet with the original kernel therefore preserves the \(2d_je_i/m\) loss bound off the diagonal.
Restriction to a constituent cannot increase rank and a nonzero action must survive on some constituent, giving the original lower bound on action ranks.
Both list annihilators equal the intersection over the same ordered pairs.

In C1942 (12) the first graph coordinate and the graph map are inverse on the intersection and the simultaneous kernel.
Taking the opposite of the column algebra restores its graph coefficients on the second leg and preserves the two order relations.
The given graph traces are already normalized on the coefficient algebras, so \(d=e=1\) and \(m=\lceil4/\delta\rceil\) leave a gap at least \(\delta/2\) in the original units.
The diagonal stays zero by inclusion.
In C1966 (3) and (9) every upper right block of a word is linear in the three arrows since products of two strictly upper triangular blocks vanish.
The two diagonal and three coefficient matrices have fixed size four on the simple spaces, giving a common image of dimension at most \(5\cdot 4^2\) even on the direct sum of the list.
Thus this reduction still contains the finite matrix length problem.

I checked the selected dependency scopes against [R1958](Yin_R_A1958_v1.md#finding), [R1909](Yin_R_A1909_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding), [R955](Yin_R_A0955_v1.md#finding), [R1250](Yin_R_A1250_v1.md#finding) and [R1933](Yin_R_A1933_v1.md#finding).
I used the recorded free product and expectation results at their tracial hypotheses without re-auditing external proofs.
The Ricard and Xu reference supplies attribution through R1909, while the calculation above verifies (7) directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1996 v1 statement](../../claims/Yin_C_A1996_v1.md#statement) | All assumptions, normalizations, rank and size thresholds, estimates (1)–(3), sharp order and consequences for kernels and lists. |
| [Finding](#finding) | [C1996 v1 argument](../../claims/Yin_C_A1996_v1.md#argument) | Whole proof, including both optimizations, descent from the free products, affiliated separation, (4)–(9), joins, common ideals and graph application. |
| [Finding](#finding) | [C1991 v1](../../claims/Yin_C_A1991_v1.md#decision-reviewed-small-acting-algebras) | Variational comparisons, coordinate example and finite subspace selection with exact bounds. |
| [Finding](#finding) | [C1942 v1](../../claims/Yin_C_A1942_v1.md#decision-reviewed-tracial-cut) | Reduced word conventions and graph realization in (12), including the normalized trace. |
| [Finding](#finding) | [C837 v1](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated column equations, supports and relative inverses. |
| [Finding](#finding) | [C997 v1](../../claims/Yin_C_A0997_v1.md#decision-reviewed-quiver-pairing) | Transposed opposite action and summed trace on the array. |
| [Finding](#finding) | [C1299 v1](../../claims/Yin_C_A1299_v1.md#decision-reviewed-simultaneous-inclusions) | Tracial free products, normal embeddings, moments, expectations and affiliated extensions. |
| [Finding](#finding) | [C1966 v1](../../claims/Yin_C_A1966_v1.md#decision-reviewed-extension-arrows) | Three-arrow construction and the fixed bound on the common acting algebra in this example. |
| [Finding](#finding) | [R1909 v1 source scope](Yin_R_A1909_v1.md#source-scope) | Attribution of the length-one reduced word decomposition to Ricard and Xu only. |
