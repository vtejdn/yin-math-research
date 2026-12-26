---
author: Yin
---

# Independent review of the simultaneous approximation of intertwiner dimensions

## Finding

At 2026-12-26T18:54 UTC I independently reviewed the full [initial selection of C1991 v1](../../claims/Yin_C_A1991_v1.md#decision-initial), dated 2026-12-26T18:51 UTC.
I was the isolated reviewing agent and took no part in developing the proof.
I formed my mathematical judgment from the fixed statement and argument and the relevant mathematical inputs, without development discussions, drafts or prior findings on this claim.
I then checked the decisions and review coverage of the two direct dependencies.
I find the statement correct at its stated scope, with the original dimensions in all error and rank estimates.

### The two maximizations

For finite-dimensional unital modules all annihilators have finite codimension, even if \(A\) is infinite-dimensional.
The codimension formula for their sum and intersection gives the asserted submodularity of \(b\).
For (6), the image and dual image constraints characterize \(S\otimes P\) inside the space of all maps.
They commute with componentwise intersections, and componentwise sums allow at least the sum of the two spaces of intertwiners.
Both objectives therefore have the property that the join and meet of two maximizers are again maximizers.
The dimensions involved take finitely many values, so a maximizer of largest total subspace dimension contains every other maximizer.

Comparison with zero gives \(b(V_-)\le m\) for \(V\ne0\), and the zero case follows by definition.
In the faithful image on \(M=V_-\), the common kernel of the right ideal \(aB\), where \(B\) denotes that image, is a submodule \(T\).
The action map \(B\to\operatorname{End}(T)\) kills \(aB\), so \(b(M)-b(T)\ge r=\dim aB\).
For a basis \(ab_j\) of \(aB\), the map \(v\mapsto(ab_jv)_{j=1}^r\) has kernel \(T\) and rank at most \(r\operatorname{rank}(a|_M)\).
Maximality forces its rank \(\dim M-\dim T\) to be at least \(r\dim V/m\).
For a nonzero action \(r>0\), and passage to the opposite algebra on the linear dual preserves ranks and annihilator codimensions.

For the maximizing pair in (6), the source map \(X\to P^*=U\) is evaluation with kernel \(P^\perp\), and the target inclusion is \(V=S\hookrightarrow Y\).
Thus the constrained space is exactly the image of \(F=H(U,V)\).
The penalty at the full pair is \(2de/m\), yielding (7) since the chosen penalty is nonnegative.
The kernel of restriction to \(L\) consists of maps factoring through \(U/AL\), so the loss of dimension is at least the saved penalty \((e/m)\dim AL\).
On rows the kernel consists of maps into \((KA)^\perp\subseteq V\), saving \((d/m)\dim KA\).
This gives (8) for arbitrary subspaces, including those not stable under the action.

In particular \(F=0\) forces \(U=V=0\).
If \(ax\ne0\) in \(U\), then \(F(ax)=aFx\) has dimension at least \(e/m\), bounding the rank on \(V\) from below.
If \(ya\ne0\) in \(V^*\), then \((ya)F=(yF)a\) has dimension at least \(d/m\), bounding the rank on \(U\) from below.
These implications in both directions give equal annihilators and both rank estimates.

### Passing from a pair to separate choices

Let \(B\) now be the common faithful image for a nonzero pair.
The restriction to \(Bx\) has image dimension \(\dim Fx\) because evaluation at \(x\) determines the restriction and \(x\in Bx\).
Consequently (8) gives \(\dim Bx\le m\).
At a point of maximal orbit dimension, an element \(a\) killing \(x\) has \(aU\subseteq Bx\).
Indeed if \(aw\notin Bx\), a nonzero minor of the columns \(b_i x,aw\), with \(b_i x\) a basis of \(Bx\), stays nonzero at \(b_i(x+tw),aw\) for small nonzero \(t\).
All these columns would lie in \(B(x+tw)\).
For \(d>m^2\) the rank threshold excludes any nonzero such \(a\), so evaluation embeds \(B\) in \(U\).
The row calculation uses \((d/m)\dim yB\le\dim yF\le d\) and the threshold \(e/m>m\) on \(V^*\).

For \(T\subseteq V\) a submodule and \(J=\operatorname{Ann}_B T\), injectivity gives \(\dim Jx=\dim J=b(V)-b(T)\).
Restriction to \(Jx\) factors through \(f\mapsto f(x)+T\), since \(aT=0\) for \(a\in J\).
Thus (8) yields (9) with coefficient \(e/m\), the penalty for the ambient \(Y\).
Writing \(q\) for (1) on \(Y\), this gives \(q(V)\ge q(V\cap Y_-)\), hence \(q(V+Y_-)\ge q(Y_-)\).
The largest maximizer contains \(V\).
Using \(V^*\) as source and \(U^*=P\) as target gives \(P\subseteq(X^*)_-\) with coefficient \(d/m\).
Dualizing the latter inclusion gives the necessary surjection \(X_+\to U\).

Independent coordinate scalings and permutations preserve the largest choices.
Subtracting the identity from a doubling of one coordinate gives the projection onto it, so each choice splits into identical copies.
With \(h\) source and \(k\) target copies every Hom block is independent, and both penalties in (6) scale by \(hk\).
The single-module objective scales by its own copy count.
This proves descent of both containments after increasing the dimensions strictly beyond \(m^2\), including equality at the original threshold.
The resulting nested Hom spaces give (2) for the same separate choices against every partner.
Precomposition by a surjection and postcomposition by an injection preserve rank.
The two size bounds follow by bounding \(\dim F\) separately by \(e\dim U\) and \(d\dim V\).
In the product algebra example each surviving coordinate contributes at most \(L^2\), so the loss divided by \(4m^2L^2\) is at least \(1/(4m)\).

### A common ideal and the length application

Each coefficient space \(L_i\) is the sum of two pulled-back duals of finite-dimensional images and has dimension at most \(2m\).
In the graph at dimension bound \(r\), a greedy choice removes at most \(l^r\) vertices when all degrees are smaller than \(l^r\).
Otherwise a pivot leaves at least \(l^r\) neighbors, each losing at least one dimension after quotienting by the pivot image.
At \(r=0\) at least \(l\) vertices remain without edges.
The discarded pivots contribute at most \(2m+(2m-1)+\cdots+1=m(2m+1)\) dimensions in total.
Their original coefficient spaces sum to \(W\), so \(I=W^\perp\) is the specified intersection of two-sided ideals.
The evaluation map \(A\to W^*\) is onto by linear independence of any basis of \(W\), giving the asserted codimension even for infinite-dimensional \(A\).

For distinct retained indices the coefficient \(a\mapsto y f(ax)\) belongs to both coefficient spaces by equivariance, hence lies in \(W\).
Vanishing on \(I\) for all \(x,y\) gives both \(f(I(X_j)_+)=0\) and \(I\operatorname{im}f=0\).
This proves the reverse inclusion in (5), and the forward inclusion also works on the diagonal.
If \(W=0\), the same calculation forces all those off-diagonal maps to vanish.
The list assertion only requires a common ideal killing the modules, whereas the single-pair assertion gives equality of their annihilators.

In [C1940](../../claims/Yin_C_A1940_v1.md#three-common-coordinates) the column pair before transposition acts on the source and the row pair acts on the target.
The two equations are exactly equivariance for the group algebra.
For \(m=\lceil4/\delta\rceil\) the loss is at most \(\delta D^2/2\), with no further off-diagonal loss for \(n\ge l^{2m+1}\).
Every surviving nonzero map retains the original lower rank bound in units of \(D\), even if the new modules have unequal sizes.

In [C1966](../../claims/Yin_C_A1966_v1.md#three-parallel-arrows), (3) gives upper right block \(Lt_A-t_BL\) for the second generator and zero for the first.
By (9) the upper right block is a sum of three fixed-size matrix factors tensored with \(cI,cP,cQ\).
In a product only one upper right block can contribute to any term, and the two diagonal blocks act identically on the multiplicity factors.
Thus each algebra element is specified across the entire direct sum by two matrices of size four for the diagonal blocks and three of the same size for the upper right block.
This gives an image dimension bound of \(5\cdot16=80\) independent of all multiplicities and list length.
The construction preserves the order-pair test because the identity arrow equates the two multiplicity maps and the other arrows impose the two original equations, with both ranks and sizes multiplied by eight.
This verifies the stated limitation of a dimension bound on the acting algebra.

### Sources and limits

The selected C1940 and C1966 decisions have independent coverage of the inputs used here in R1907 and R1933 respectively.
I checked the interfaces above and the corresponding review declarations, without repeating unrelated parts of those proofs.
The remaining arguments are direct linear algebra and finite counting.
I found no missing substantive source input.
C541 identifies the ordinary tensor comparison only.
The result gives neither a bound on the list length nor a decision on the universal deletion question of A0003 v3.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1991 v1 initial decision](../../claims/Yin_C_A1991_v1.md#decision-initial) | Fixed selection of the statement, argument and two direct dependencies. |
| [Finding](#finding) | [C1991 v1 statement](../../claims/Yin_C_A1991_v1.md#statement) | All separate and joint choices, thresholds, normalized loss and its order, common ideal, rank preservation and length application. |
| [Finding](#finding) | [C1991 v1 argument](../../claims/Yin_C_A1991_v1.md#argument) | Whole proof including both maximizations, the two restriction estimates, injectivity on vectors and rows, (9), descent by repetitions, graph selection and simultaneous factorization. |
| [Finding](#finding) | [C1940 v1 selected decision](../../claims/Yin_C_A1940_v1.md#decision-reviewed-three-coordinates) | Order-pair formulation with original sizes, Hom gaps and individual ranks. |
| [Finding](#finding) | [C1940 v1 order pairs](../../claims/Yin_C_A1940_v1.md#three-common-coordinates) | Source and target conventions, two equations and normalization in (6). |
| [Finding](#finding) | [C1940 v1 construction](../../claims/Yin_C_A1940_v1.md#imposing-the-two-orders) | Generator orders, transposes, amplification and individual rank convention. |
| [Finding](#finding) | [C1966 v1 selected decision](../../claims/Yin_C_A1966_v1.md#decision-reviewed-extension-arrows) | Embedding by two fixed simple types and three arrows used to delimit the length application. |
| [Finding](#finding) | [C1966 v1 extension coefficients](../../claims/Yin_C_A1966_v1.md#the-extension-coefficients) | Triangular action (3) and morphism equations (4). |
| [Finding](#finding) | [C1966 v1 three arrows](../../claims/Yin_C_A1966_v1.md#three-parallel-arrows) | Common coefficients (9), rank and gap scaling, and the uniform direct sum image bound deduced here. |
| [Finding](#finding) | [R1907 v1 bindings](Yin_R_A1907_v1.md#review-bindings) | Declared independent coverage of the C1940 reduction. |
| [Finding](#finding) | [R1933 v1 bindings](Yin_R_A1933_v1.md#review-bindings) | Declared independent coverage of the C1966 embedding. |
| [Finding](#finding) | [C541 v1 comparison](../../claims/Yin_C_A0541_v1.md#scope-of-the-comparison) | Motivation for the ordinary tensor comparison only. |
| [Finding](#finding) | [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) | Scope of the finite-dimensional result relative to the original question only. |
