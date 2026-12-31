---
author: Yin
---

# Independent review of the rank bounds for sums of tensors and alternation

## Finding

At 2026-12-31T22:00 UTC an isolated agent for Yin checked the entire statement and argument of C2825 v1 and found all four conclusions valid with the stated input from C1106 v1.
The reviewer had no part in developing the proof and received the mathematical text, the statement of C1106 v1 and the A0006 v2 contract without prior findings, assessments or development discussion.

### Scaling and multiplication

Write \(P=\operatorname{rp}X\).
The identities \(X^*=PX^*\) and \(P=X^*(X^*)^\dagger\) give both inclusions of the affiliated images, also after left multiplication by \(a\) or \(e\).
Thus \(\operatorname{lp}(aP)=\operatorname{rp}(Xa^*)\) and \(r(eP)=r(eX^*)=r(Xe)\).
The two middle factors in \(Xa^*(a^*)^{-1}Y\) cancel in that order.
The support identities give \(X'Y'=X'P_aQ_aY'\), and multiplying by the relative inverses on the left and right recovers \(P_aQ_a\).
These factorizations work for rectangular affiliated matrices since the coordinate inclusions preserve polar decompositions and the relative inverses.
For a simple tensor the absolute values of its two factors act in separate coordinates, so the support of their product is the tensor of their supports.

The source trace in C1106 is \(\operatorname{Tr}_m/m\), and the target trace is \(\operatorname{Tr}_m\otimes\tau_M\).
Consequently the inclusion has trace factor \(m\), its adjoint takes \(P_a\) to \(mU_a\), and the deficit at \(t=m\kappa(X)\) is the supremum of \(\kappa(X)\operatorname{rank}_{\mathbb C}e-r(Xe)\).
Every term is nonpositive and \(e=0\) gives zero.
The normalized trace of \((tI-mU_a)_+\) is precisely \(\operatorname{Tr}_m((\kappa(X)I-U_a)_+)\), which dominates \((\kappa(X)-\lambda_{\min}(U_a))_+\).
Hence C1106 (1) gives the required sequence without assuming an invertible optimizer exists.

In the product algebra \(Q_aP_aQ_a\) lies between zero and the initial projection of \(P_aQ_a\).
Its summed trace is \(\sum_{i,j}(U_a)_{ij}(V_a)_{ji}\) by cyclicity and the product trace.
Since \(V_a\) is positive with trace \(r(Y)\) for every \(a\), the least eigenvalue estimate survives the varying second factor.
Testing \(Xe\) on a nonzero vector in the image of \(e\) and \(Y\) against a nonzero row gives the two scalar lower bounds in (1), including zero ranks.

### Alternation and the error bound

Each omitted list has minimum combination rank at least \(\delta(x)\) by extending coefficients by zero.
The column rank dominates each component rank, so the induction multiplies the preceding lower bound by \(\delta(x)/m\), starting with equality for one entry.
Right multiplication by \(p^{\otimes m}\) replaces every entry by \(x_i p\), a dependent list when \(p\) is the kernel projection of a nontrivial combination.
This gives the upper bound by the product trace.
For disjoint indicators the minimum rank is \(h\) and the alternating support has measure \(m!h^m\), whose ratio to \(h^\alpha\) tends to zero for every \(\alpha<m\).

At length \(j\), if the alternating tensor has rank at least \(1-\epsilon\), the rank of each linear combination lies within \(\epsilon^{1/j}\) of an integer by the kernel estimate and the trivial zero case.
Otherwise the hypothesis forces the alternating tensor to have rank at most \(\epsilon\).
Eliminating a variable from a relation of nearly minimal rank costs at most \((j!\epsilon)^{1/j}\) up to arbitrary slack, because even a large nonzero scalar preserves rank.
The remaining list is an original sublist.
Both costs are bounded up to slack by \(j\epsilon^{1/m}\), and each length occurs at most once.
The rank difference inequality and \(\sum_{j=1}^m j\le m^2\) give (3) after removing the slack, also for \(\epsilon=0\).

### Ultraproducts and scope

A scalar family has site ranks zero or one, so its class vanishes exactly when it is zero on a set in the ultrafilter.
This identifies the common central field with the algebraic ultraproduct \(K\).
Rank subadditivity and the product bounds give the quotient ideals, and the commuting inclusions therefore define the balanced map.
In a shortest presentation of a nonzero tensor, dependence over this field on either side would eliminate a term.

At a site put \(h=(1+\sum_j x_j^*x_j)^{-1/2}\).
It is invertible in the affiliated algebra and \(h x_j^*x_j h\le 1-h^2\), so right multiplication preserves every combination rank and makes the entries bounded.
Normality of the trace gives the rank as the increasing supremum of the continuous truncated traces in the argument.
Lower semicontinuity on the compact unit sphere gives minimizers.
If the minimum ranks tended to zero along the ultrafilter, the minimizing coefficients would yield a dependence over \(K\), since a fixed coordinate has modulus at least \(1/\sqrt m\) on a set in the ultrafilter.
The two lists thus have positive limiting minima, and (1) gives positive image rank in (4).

The only substantive result used beyond elementary affiliated operator and trace facts is [C1106 v1, formula (1)](../../claims/Yin_C_A1106_v1.md#optimal-law-and-optimal-projections).
Its locator and applicability were checked against the supplied statement.
Its proof and source history were outside this review.
No further source gap was identified in the argument.
These rank estimates alone decide neither determinant finiteness nor the uniform lower bounds in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2825 v1 statement](../../claims/Yin_C_A2825_v1.md#statement) | All hypotheses and conclusions (1) through (4), including sharpness of the exponent in the lower bound in (2). |
| [Finding](#finding) | [C2825 v1 argument](../../claims/Yin_C_A2825_v1.md#argument) | Whole argument, including scaling, alternation, error accumulation and the algebraic ultraproduct map. |
| [Finding](#finding) | [C1106 v1 statement](../../claims/Yin_C_A1106_v1.md#statement) | Formula (1) taken as given and checked for applicability to the scalar matrix inclusion. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope comparison only. No Task completion review. |
