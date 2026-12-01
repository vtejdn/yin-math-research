---
author: Yin
---

# Independent review of three external boundaries over a cyclic subgroup field

Review time: 2026-12-01T17:50 UTC.
Human record author: Yin.
The review was performed by an agent outside the substantive development of the candidate, using its fixed statement and argument and the necessary inputs identified below.
No development draft, proof-generation dialogue, or author explanation was supplied or consulted.
The candidate's statement and argument were read and an initial mathematical judgment was formed before its assessment was read.
Dependency assessment tables were visible with their source texts; no earlier R finding was used as a substitute for checking the present argument.

## Inputs and scope

The target is the worktree revision of [C193 v2, Statement](../../claims/Yin_C_A0193_v2.md#statement) and [Argument](../../claims/Yin_C_A0193_v2.md#argument) inspected at the review time.
The review covers both sections in full, including the original operator witnesses, both coefficient sides, all three fractional differences, the conditional recovery, the actual abelian example, the repeated-label obstruction, and the stated open boundary.
The exact dependency interfaces actually used are declared in the bindings below.
The review does not certify the other assertions of C131, C189 or C193 v1, or completion of A0003.

## Three external boundaries

The statement and its complete argument are mathematically supported under their stated hypotheses.
No unresolved mathematical gap was found in this bounded result.

### Original rank and coefficient sides

The finite-rank identification used in [C131](../../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) is complex linear when the second vector represents the functional \(\xi\mapsto\tau(w\xi)\).
For right multiplication \(\rho_g\), direct calculation gives
\[
 [\rho_g,\Theta(v\otimes w)]
   =\Theta(vg\otimes w-v\otimes gw).
\]
Thus an actual complex rank decomposition of each original operator gives the corresponding number of simple tensors.
Multiplication on the outer sides by the given affiliated units preserves that complex tensor rank.
The minus sign in the choice \(T_i=-\Theta(sl_i\otimes r_it)\) gives precisely \(sP_eb-aP_et\).
The target uses the resulting implication from original witnesses to the complex identity before taking the quotient over \(B\); it does not infer a lifting theorem from an arbitrary balanced model.

The cyclic calculation identifies \(B=D_H=\mathbb C(h)\).
A bounded group unitary in \(U_H\) is in \(\mathcal N(H)\), so its Fourier support shows that \(g\notin H\) implies \(g\notin B\).
The right coefficients of \(B+gB\) and the left coefficients of \(B+Bg\) are used on their correct sides.
If \(ld=0\) for a nonzero right binomial \(d\), its assumed invertibility forces \(l=0\).
The left version proves the dimension assertion for \(F_i\).
This verifies both endpoint dimensions without assuming \(l_i\) or \(r_i\) invertible.

For \(u\notin B\), independence of \(1,u\) on both sides gives tensor rank two and the exact factor spaces \(W_E,W_F\).
The contractions and quotient maps are maps of the indicated one-sided \(B\)-spaces.
The matrix factorization through \(B^{2k}\) has factors of ranks \(a,b\), and the dimension of the intersection of its intermediate image with the first map's kernel is at most \(2k-a\).
This gives rank at least \(a+b-2k\).
No central action of \(B\) on \(U\), or \(B\)-linearity of the boundary operation, is used.

The zero-, one- and two-term cases in C193 v1 were checked at the interfaces used here.
They apply after discarding subgroup-label boundaries and zero factors, with repeated labels allowed.
Their unit assumptions are exactly the two assumptions retained in the target.

### Intersections, simultaneous bases and units

If an endpoint space containing \(1,u\) lies in \(wD\), the equations \(1=wc\), \(u=wd\), with \(c,d\in D\), give \(w=c^{-1}\in D\) by direct finiteness and division closure.
The analogous left statement uses \(Dw\).
The finite-tracial facts needed here are covered by the accepted affiliated-algebra interface in [MSY23-U004](../literature/MSY23/Yin_U004.md#msy23-u004): a zero kernel gives an affiliated inverse, and a one-sided inverse is two-sided.
Their hypotheses hold for \(\mathcal N(G)\); no division-ring assertion about \(D_G\) is imported.

A nonzero intersection of \(E_1,E_2\) gives a common point \(w=l_id_i\), with both \(d_i\) units, so their sum lies in \(wD\).
If \(E_3\) intersects this sum, solving for \(l_3\) gives the same containment for all three planes.
If it does not, the first-factor quotient preserves independence of the third term's two factors.
Its second factor space is exactly \(F_3\), while it is contained in \(W_F\) by the left side of the tensor identity.
Therefore \(F_3=W_F\), and \(1=dr_3\), \(u=nr_3\) give \(u=nd^{-1}\in D\).
The second-factor proof reverses the multiplication sides correctly.
Thus nonmembership in \(D\) forces disjoint pairs on each side, hence \(a,b\ge4\), and the rank bound forces \(a=b=4\).

Both projections of \(E_3\) onto \(E_1,E_2\) are isomorphisms because all three pairs are complementary.
The chosen \(d_i,n_i\) are right independent, so \(d_i^{-1}n_i\notin B\).
The coefficients and their inverses lie in the stated subgroup division closure: the subgroup embedding preserves kernel and adjoint-kernel projections and the faithful trace, and hence affiliated invertibility.
This checks the claimed subgroup membership, including its noncommutative order.

For \(f_1-f_3\) or \(f_2-f_3\) invertible, equation (7) solves for one \(w_i\) as the other times an element of \(D\).
For \(f_1-f_2\) invertible, the rearrangement
\[
 w_1(f_1-f_2)=w_3(f_3-f_2)
\]
does the same.
In every case all three \(E_i\) lie in one \(wD\), contradicting nonmembership.
Thus all three differences must be nonunits, and zero differences have not been excluded.
Under (9), equality of the corresponding fractions would place their common value in \(B\), contrary to their construction.
Their nonzero difference lies in the indicated division ring and is therefore a unit in \(U\).
This proves exactly the conditional recovery asserted, without deriving either hypothesis in (9) from the binomial assumptions.

### Abelian witnesses and incidence

In the abelian example, \(d=x+y-2z\) vanishes on a Haar-null set by conditioning on \(y,z\), so its affiliated inverse exists.
Direct substitution gives
\[
 l_1-l_2=1,\qquad l_1x+l_2y=z(l_1+l_2),
\]
and expansion of the three tensor boundaries gives equation (11), with coefficients \(2,2,-1\).
This calculation occurs over \(\mathbb C\), before balancing.

The denominator \(s=t=d^*d(1+d^*d)^{-1}\) is bounded and injective.
The identity \(s/d=d^*/(1+d^*d)\) shows that \(a,b,sl_i,r_it\) are all bounded.
Each numerator \(l_i\) is nonzero, and multiplication by \(s,t\) preserves nonzeroness.
The resulting three operators are bounded and have actual complex rank one.
The commutator calculation above verifies the original equation with no witness at \(h\).

For a relation among \(e_1,e_2,e_3,e_4\), multiplication by \(d\) yields coefficients of \(xz,yz,x,y\) that separately force the coefficients of \(e_1,e_3,e_4,e_2\) to vanish.
This comparison is valid over \(\mathbb C(h)\) because the independent torus coordinates satisfy no nonzero Laurent-polynomial relation.
The resulting three planes are the two complementary coordinate planes and their diagonal graph.
Both endpoint sides therefore have dimension four with every pair complementary.

For each external generator, a nonzero binomial over \(\mathbb C(h)\) has a Haar-null zero set after clearing its \(h\)-denominator and conditioning on \(h\).
This establishes both sides of (1).
The \(xy\)-coefficient excludes \(u\in B\), while the displayed fraction gives \(u\in D\).
The example consequently disproves the proposed incompatibility of the plane configuration with original witnesses, but gives no counterexample under the extra assumption \(u\notin D\).

### Repeated labels and the remaining boundary

Expanding the proposed equal-label recombination and applying only the valid balancing relation gives exactly
\[
 l_2[c,g]\otimes_B r_1-l_2\otimes_B[c,g]r_1.
\]
Thus preservation of the unlabelled balanced tensor does not preserve its boundary in general.
In \(F(h,g)\), the two words \(hg,gh\) are distinct and outside \(H\), so \(hg-gh\notin B\).
Its balanced difference has rank two by the earlier factor-space argument, verifying an actual group example with nonzero error.
This checks a failure of the coefficient manipulation, not of rational recovery.

The scalar same-label argument in C189 does use a complex eigenvector.
The displayed matrix over \(\mathbb C(h)\) has characteristic polynomial \(X^2-h\), which has no root in that field because the order of a rational square at zero is even.
The target correctly limits this abstract example to the failed eigenvector principle.
It asserts neither original group witnesses for that matrix nor a removal of the commutator error when an eigenvector exists.

The argument retains repeated labels and coincident fractions, and does not infer a nonzero four-site polynomial, pair-subgroup finite abelianization, or division of a subgroup closure from (1).
No part of this review resolves those remaining cases or the unrestricted three-external-rank question.

### Source and verification limits

The needed local tensor, cyclic-field and two-term arguments were checked directly.
The finite-tracial affiliated-algebra foundations were reused at the exact recorded scope of MSY23-U004; their original general construction was not re-audited.
The comparison with C189 concerns its scalar same-label mechanism only.
No new literature-priority conclusion, computer-assisted proof, formal verification or Task-completion conclusion is claimed.
The source attribution required for the reused affiliated-algebra interface is identified above; an exhaustive bibliographic survey was outside this proof review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Three external boundaries](#three-external-boundaries) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Three external boundaries](#three-external-boundaries) | [C193 v2 statement](../../claims/Yin_C_A0193_v2.md#statement) | Entire stated necessary reduction, conditional recovery, actual example, repeated-label limitation and unresolved scope. |
| [Three external boundaries](#three-external-boundaries) | [C193 v2 argument](../../claims/Yin_C_A0193_v2.md#argument) | Entire argument, including all equations (1)--(12), both endpoint sides and actual bounded witnesses. |
| [Three external boundaries](#three-external-boundaries) | [C189 endpoint spaces](../../claims/Yin_C_A0189_v1.md#endpoint-spaces) | The actual complex rank decomposition, outer denominator operations and passage to the balanced identity. |
| [Three external boundaries](#three-external-boundaries) | [C189 scalar mechanism](../../claims/Yin_C_A0189_v1.md#the-obstruction-at-total-rank-three) | Only the scalar simultaneous-basis and same-label eigenvector/recombination mechanism used for comparison; no new review of its four-site or character conclusion. |
| [Three external boundaries](#three-external-boundaries) | [C193 v1 one term](../../claims/Yin_C_A0193_v1.md#one-rank-outside-the-subgroup) | The zero- and one-external-term implications needed before the three-term reduction. |
| [Three external boundaries](#three-external-boundaries) | [C193 v1 two terms](../../claims/Yin_C_A0193_v1.md#two-ranks-outside-the-subgroup) | The recovery implication for at most two external terms under the two binomial-unit assumptions, including repeated labels. |
| [Three external boundaries](#three-external-boundaries) | [C131 original equation](../../claims/Yin_C_A0131_v1.md#statement) | The bounded fraction and finite-rank equation conventions only. |
| [Three external boundaries](#three-external-boundaries) | [C131 tensor identification](../../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) | Complex finite-rank identification, commutator sign and outer denominator operations; no reliance on its regular-closure equalizer theorem. |
| [Three external boundaries](#three-external-boundaries) | [Cyclic field](../../ledger/Yin_L_A0002_v1.md#cyclic-rational-functions) | Identification of the cyclic division field and invertibility of its nonzero elements for infinite-order h. |
| [Three external boundaries](#three-external-boundaries) | [MSY23 finite-trace foundations](../literature/MSY23/Yin_U004.md#msy23-u004) | Reused accepted affiliated-algebra foundation and its finite-trace invertibility/direct-finiteness consequences, with the original foundational proof outside this review. |
