---
author: Yin
---

# Independent review of the power and exponential tests for rationality

## Finding

At 2026-12-26T20:21 UTC I found the full statement and argument of [C2002 v1](../../claims/Yin_C_A2002_v1.md#decision-initial) correct, including the bound (5) and the exceptional set uniform in the input in the exponential case.
I reviewed the proposal dated 2026-12-26T20:19 UTC as a separate agent for Yin with no role in developing the proof.
I first checked the fixed mathematics, the [A0003 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the mathematical passages used from the five direct dependencies, without development discussions, drafts or prior findings.
After forming my judgment I checked the selected decisions and the scope of their review bindings.
I use those inputs at the interfaces below, without a new audit of their other conclusions or earlier sources.

### The finite count

On affiliated rows the image of right multiplication by \(Y\) is the summand given by \(Y^\dagger Y\), since \(zY^\dagger Y=(zY^\dagger)Y\).
The kernel is given by \(I-YY^\dagger\).
The two support traces agree, so dimension subtraction also works on a summand by first projecting the domain and subtracting the complementary kernel.
This proves the formula \(a-a_0={\rm t}(P)\) and justifies using algebraic evaluations even for unbounded coefficients.
For \(n=1\) multiplication by \(v_1\) leaves the rank unchanged.

For \(n>1\) each of the two dimensions belongs to \([0,b]\), giving at most the stated number of pairs of bins.
After \(j\) choices, any new collision of sums has a nonzero coefficient at the new index, so at most \(2(n-1)(2n-1)^j\) values are forbidden, including repeats.
The strict excess assumed in the contradiction suffices through \(j=L-1\).
Even repeated scalar points pose no problem in the next selection.
Removing bases of evaluation functionals from \(nD^2\) indices gives at least \(nD\) bases, and the nested spans coincide whenever their positive dimensions agree.
Hence \(n\) blocks determine the same restrictions up to degree \(m\ell\).
The product of the \(m\) successive dimension ratios is \(h_{m\ell}\le D\), which gives (7).

Testing the product at \(h_{d+\ell}\) independent evaluations costs at most \((b-A_0)h_{d+\ell}\) dimensions.
One basis of evaluations in degree \(d\) bounds the kernel of restriction to the first \(n\) components by \((B_0+\eta)h_d\).
Thus the loss from degree growth is at most \((b-A_0)\eta h_d/b\le\eta h_d\), and (8) follows.
For (9), the coefficient of the selected monomial is, up to a common sign, the product of the \(n\) evaluation determinants, by summing independently over permutations in each block.
Distinct assignments of powers stay distinct after substitution by the choice of the parameters.
The resulting Laurent polynomial has null zero set for Haar measure.
In the exponential case the derivative Vandermonde matrix rules out identical vanishing, and the compact spectral interval meets only finitely many zeros of the entire function.
The inverse in the abelian affiliated algebra consequently acts on the right of arbitrary affiliated rows, without commuting past their entries.
Adding the \(nh_d\) strict bounds on the coordinate images now gives a dimension below \((A_0-B_0-3\eta)h_d\), incompatible with (8).

### The two uniformity arguments

For (6) take \(Q=A^\dagger A\).
The identities \(A=AQ\) and \(Q=A^\dagger A\) imply equality of the ranks of \(Av\) and \(Qv\).
The graph equations for the relative inverse in C837 use only the support identities, so the extension in C973 to affiliated letters applies.
Taking adjoints gives the required row systems for the image of \(Q\).
Allowing conjugate scalar coefficients to vary separately enlarges each family and leaves countably many finite expression shapes.
The union over those shapes and \(\epsilon=1/j\), \(j\ge2\), covers every strict failure before rank closure.
Both ranks change by at most the rank of the matrix error, which passes the inequality to the closure.
The identity gives equality, while \((-g^{-N},1)\) has rank one and annihilates the corresponding column at that \(N\).

For (10) the fixed left multiplier \(q=(1+uu^*)^{-1/2}\) is an affiliated unit and \((qu)(qu)^*\le I\).
Thus (11) has a bounded polynomial representative with unchanged rank, and C128 gives a closed algebraic locus and attainment of the maximum of \(\operatorname{rk}K\) on it when nonempty.
At maximum \(n\) the nested row supports of the top and full matrices in (11) have equal traces and hence coincide.
This gives the required row \(a\), with \(a_1=1\).
Any local map on the span of its entries sends the first entry to zero and the remaining column relations to zero by right translation.
Its row of values is killed by \(K\), so full row rank would force local uniqueness on a space of dimension at most \(n\), contradicting \(r<r_*(u)\).
The gap is therefore positive for this fixed input, with the empty locus vacuous.

### The two ranges

For the trace functional \(\xi\mapsto\tau(b\xi)\) the representing vector is \(b^*\).
Thus the requested vectors \(c(x^*)^k\) give second factors \(x^kc\), and right division by \(c\) leaves \(x^k\) in that order.
The factors are independent by Haar measure or the nonatomic law of \(g+g^{-1}\) and injectivity of the real exponential with nonzero parameter.
In the construction from local uniqueness in C2000 this independence suffices for both range equalities after projection, since the first factors form a basis modulo \(\mathbb C c\).
Its simultaneous positive denominator clears the finite list on both sides, including \(u\) and all input tensor factors, giving the optional boundedness at rank \(r_*(u)\) whenever finite.

Conversely the first column \(e_1\) forces the first coordinate of each kernel row to vanish.
The remaining rows of values correspond by C137 to local maps, which kill the discarded term and send each commutator tensor to zero after multiplication.
This gives precisely \(P'v_r(x)=0\) for the kernel after deletion of the first row.
Its trace is \(n-\operatorname{rk}K\), so a witness of any fixed rank \(0<r<r_*(u)\) forces an exception in (4) by (10) with \(\epsilon<\min(1,\delta/r)\).
Rank zero is possible exactly for scalars.
Finite unions over any fixed smaller bound prove eventual equality at finite minimum and divergence at infinite minimum, also with the optional bounds.
For exponentials every such \(P'\) lies over the regular closure of the group algebra.
Using (6) for the whole countable group tuple and taking the union over infinite order \(g\) excludes every nonzero \(P'\) simultaneously, independently of \(u\) and the marking.
The trivial group needs only the zero tuple.
These tests leave the original deletion question in A0003 open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2002_v1.md#decision-initial) | Fixed proposal of 2026-12-26T20:19 UTC and the five dependencies used below. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2002_v1.md#statement) | Both tests, rank minima including infinity, optional bounds, finite and countable exceptional sets, quantitative estimate and sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2002_v1.md#argument) | Whole proof of (1)–(12), including the two selections of indices, dimension inequalities, determinant, closure, uniform gap and range calculations. |
| [Finding](#finding) | [C2000](../../claims/Yin_C_A2000_v1.md#decision-reviewed-two-ranges) | Tensor identity (6), both range equalities from local uniqueness and simultaneous clearing with the new second factors. |
| [Finding](#finding) | [C137](../../claims/Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Part 1 for the fixed marking and the local map correspondence for the relation matrix. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Algebraic images, supports, dimension subtraction and the graph description of regular expressions. |
| [Finding](#finding) | [C973](../../claims/Yin_C_A0973_v1.md#decision-reviewed-compact-projections) | Projected systems with arbitrary affiliated letters and finitely many auxiliary coordinates for each expression. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Closed sublevels for the normalized augmented matrix and rank attainment on each irreducible component. |
