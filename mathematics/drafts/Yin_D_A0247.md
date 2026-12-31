---
author: Yin
---

# DoS on cutting a signed trinomial along one abelian coset

On 31 December 2026 UTC I tested a possible use of the [two low vectors in C1965](../claims/Yin_C_A1965_v1.md#statement) for Yin's [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md).
This is a delegated exploration with no independent review.
The [graph test](../claims/Yin_C_A2644_v1.md#statement) and the [proposed reduction at the first positive independent measure](../claims/Yin_C_A2651_v1.md#statement) both lead to the question of injectivity and a uniform lower bound for signed trinomials even on a perfect group.
C1965 permits simultaneous prescriptions at finitely many sites on one abelian coset on each side.
I tested whether a single such coset on one side could support a cut, even allowing the entire coset at no cost.
An actual cut would give a bound for two spectral projections using a multiplication operator on the group.
There is an obstruction on every perfect group.

## The components after deleting an entire coset

Let \(S\) be a finite generating set of \(G\) containing \(e\).
Write \(c_g,r_g\) for the column and row at \(g\) and join \(c_g\) to \(r_{sg}\) for \(s\in S\).
Assume \(G_{\mathrm{ab}}\) finite and let \(H\le G\) be abelian.
Delete all columns with index in \(H\), keeping all rows.
This suffices for any one coset by right translation and conjugation of the subgroup.

I obtain a transitive right action of \(H\) on the connected components.
With \(K\) the stabilizer of the component of \(r_e\), the component set identifies with \(A=H/K\), and there is a surjection
\[
                        G_{\mathrm{ab}}\longrightarrow A.
\]
Thus for perfect \(G\) the remaining graph is connected.
The same applies after exchanging rows and columns, using \(S^{-1}\).
The graph assertion does not require torsion-freeness or any signs.

To see transitivity let \(u\) be a real function on the components constant on each \(H\)-orbit.
Write \(d_s=u(r_s)-u(r_e)\), reading \(u\) on rows through their components.
Along a path step \(r_{sg},c_g,r_{tg}\) in the original graph the change of \(u\) is
\[
                \mathbf 1_H(g)(d_t-d_s).
\]
Outside \(H\) the intervening column remains, and inside \(H\) the formula is orbit invariance.
For a closed row path translate it on the right by \(a^{-1}\), once for each right coset \(Ha\) visited by its columns.
Add the zero total changes.
Every step contributes exactly once, so the sum of \(d_t-d_s\) around the original path is zero.
In particular \(s\mapsto d_s\) defines a homomorphism to \(\mathbb R\), since a word in the generators and their inverses is read by steps with one of \(s,t\) equal to \(e\), in the order of left multiplication.
The homomorphism vanishes by finite abelianization.
All rows are connected in the original graph, so \(u\) is constant.
Taking orbit indicators proves transitivity.

Since \(H\) is abelian, label the components by \(A\) so that \(r_e\) has label zero and right multiplication by \(h\) adds \(\bar h\).
Let \(b(g)\) denote the label of \(r_g\).
The same formula for the change now holds with \(d_s=b(s)\) valued in \(A\), because \(b(sh)=b(s)+\bar h\) for \(h\in H\).
Adding over cosets again gives a homomorphism \(G\to A\) taking \(s\) to \(b(s)\).
It is onto since changes along row paths generate all component labels.
The function \(b\) itself is not that homomorphism when \(A\ne0\) and \(H\ne G\), since \(b(sg)=b(g)\) for every \(g\notin H\) and some \(s\) has \(b(s)\ne0\).

For a fixed perfect marking there is even a common bound for the length of paths connecting all \(r_s\) after the deletion, independent of \(H\).
It suffices to fix finitely many relator words whose exponent vectors generate the entire integer lattice on \(S\setminus\{e\}\).
Such a list exists by perfectness.
Otherwise take a sequence of marked groups satisfying those relators, with abelian subgroups and unbounded shortest connecting lengths for some fixed pair of rows.
Pass to a diagonal subsequence on which each word's equality to the identity and membership in the distinguished subgroup eventually stabilize.
The limiting relations define a quotient of the free group, and the membership bits define an abelian subgroup there, since each violation would involve only finitely many words.
The limit is perfect by the specified relators.
A finite connecting path avoiding the subgroup columns in the limit would work eventually in the sequence, a contradiction.

## What a surviving cut would give

Use \(T=1+\alpha x+\beta y\) with distinct labels, signs \(\alpha,\beta\) and \(G=\langle x,y\rangle\).
Let \(P_t,Q_t\) be the spectral projections of \(|T|,|T^*|\) on \([0,t]\), with common regular trace \(p(t)\).
If \(D\) multiplies at site \(g\) by \(\chi(b(g))\) for a character \(\chi\) of \(A\), and \(R_H\) projects onto \(\ell^2(H)\), then
\[
 DT-TD=
 \left[\alpha(\chi(b(x))-1)\lambda_x+
       \beta(\chi(b(y))-1)\lambda_y\right]R_H D,\qquad
 \|Q_t(DT-TD)P_t\|\le 2t.
\]
The identity follows column by column from the component labels.
The estimate uses \(\|TP_t\|,\|Q_tT\|\le t\).
For a perfect group the identity has zero right side before compression.
More generally any two bounded multiplication operators on rows and columns with \(D_rT-TD_c\) supported on the deleted columns must agree with one common constant off the deletion when the complement is connected.
Then the difference is \(T\) times a multiplier on the deleted columns, so its small compressed norm follows already from \(\|Q_t T\|\le t\).

For example if \(b(x)=0\) and \(b(y)\ne0\), \(A\) is cyclic generated by \(b(y)\).
Put \(\gamma(h)=\chi(\bar h)\) on \(H\), taking \(\chi\ne1\).
On \(\ell^2(H)\) the compressions of \(P_t,\lambda_y^*Q_t\lambda_y\) commute with right \(H\)-translation and have Fourier multipliers \(f_t,k_t\) between zero and one with Haar integrals \(p(t)\).
With the convention \(\delta_h\mapsto(z\mapsto z(h))\) one gets
\[
    \operatorname*{ess\,sup}_{z\in\widehat H} k_t(z)f_t(z\gamma)
                \le \frac{4t^2}{|1-\chi(b(y))|^2}.
\]
Indeed set \(U=R_HP_t\) and \(V=R_H\lambda_y^*Q_t\) with target \(\ell^2(H)\).
The squared norm of \(V^*DU\) is the norm of
\((VV^*)^{1/2}DUU^*D^*(VV^*)^{1/2}\), and \(D\) on that target translates the Fourier variable by \(\gamma\).
In particular on almost every orbit of the finite character group, if both multipliers at \(t=0\) have a positive value somewhere on the orbit, their positive sets on it must be the same singleton.
No overlap lower bound follows just from the two equal integrals.
For example on the circle with rotations by the \(m\)-th roots of unity one may take both functions to be the indicator of the same arc of measure less than \(1/m\).
This only tests the inference from equal integrals.

A lower bound \(c\,p(t)^a\) for the displayed essential supremum with \(c,a>0\) and \(0<t\le1\) would give injectivity and
\[
        \mathcal P_G(T)\ge
        -\frac a2 \left(\frac{4}{c|1-\chi(b(y))|^2}\right)^{1/a}
\]
by integrating the upper bound for \(p(e^{-v})\) for \(v\ge0\).
Uniformity would require control of the constants and the character separation.
The cut mechanism supplies no such overlap, and on perfect groups it supplies no nontrivial character at all.
Cuts using both sides at once, directed paths with prescribed signs, or small weighted capacity away from the prescribed coset remain outside this obstruction.
The central fixed-size concentration problem is unresolved.

## Extension to a column type of a matrix

Take a finite bipartite graph of row and column types with each edge \(e\) carrying a group label \(g_e\) from column to row.
Assume the lift joining \(c_{j,h}\) to \(r_{i,g_e h}\) is connected and that deleting one column type \(j_0\) from the finite graph still leaves all row types connected to one another.
Under the same assumptions on \(G,H\), delete just the columns \(c_{j_0,h}\) with \(h\in H\) from the lift.
The component conclusion above holds without a bound on the number of types or labels.

Indeed take the same orbit-invariant \(u\) on components.
Give an edge \(e\) at \(j_0\) the value \(d_e=u(r_{i,g_e})\) for its incident row type \(i\), and every other edge value zero.
A step through a column of index \(h\) using edges \(e,f\) in order changes \(u\) by \(\mathbf 1_H(h)(d_f-d_e)\).
The sum over translated paths shows that the sum of the differences \(d_f-d_e\) vanishes on all closed paths in the finite graph with label product the identity.
On loops at one fixed row type, the sum thus depends only on the group product, by concatenating one loop with the reverse of another.
Every group product occurs by connectivity of the lift, so the sum gives a homomorphism to \(\mathbb R\), which vanishes.
Loops at any row type give the same conclusion by adjoining a connecting path and its reverse.
Each step through \(j_0\) closes to a loop using only other column types for the return, so every \(d_f-d_e\) vanishes.
This proves transitivity as before.
Now take component labels in \(H/K\), use those labels for \(d_e\) at \(j_0\) and repeat the calculation.
The homomorphism to \(H/K\) is onto because the same closing paths realize each \(d_f-d_e\), and the changes generate all component differences by connectivity of the original lift.

## Main agent continuation on 31 December 2026 UTC

I can replace the compactness argument for perfect groups by an explicit construction and obtain control of the unweighted energy off the deleted coset.
Let \(d\) be the number of incident edges at the distinguished column type.
A closed lifted row walk \(W\) has at that type a vector \(\rho(W)\) in the sum-zero lattice on the \(d\) edges.
Count a step through that column, arriving along \(e\) and leaving along \(f\), by \(\mathbf e_e-\mathbf e_f\).
The quotient by all such vectors is an image of the abelianization.
Indeed the vector for a closed base walk is additive on loops and vanishes in the quotient whenever its group product is the identity.
Every difference of two edge basis vectors occurs by closing the step through the other columns.
The lift is connected.

Use one right translate of \(W\) for each right coset \(Ha\) visited by its distinguished columns, taking that coset to \(H\).
Cut each translated loop at all the deleted columns.
The remaining paths join neighbors of such columns and project to oriented edges on the \(d\) incident types.
Label each of these new edges by \(h' h^{-1}\in H\), using its two endpoint coordinates at the deleted columns.
A path of length zero is allowed here.
For each translated loop these labels multiply to the identity.
Summed over translates, the endpoint minus starting point vector of the new edges is \(\rho(W)\), since every removed crossing is counted once.
The total length is at most \(|W|^2\).

Take finitely many loops whose vectors span the sum-zero lattice if the group is perfect.
They give a connected graph on the \(d\) types.
One may choose a single closed lifted walk for each basis difference by concatenating, reversing and changing the base point of loops, or one for each pair.
If the latter walks have lengths at most \(L\), the paths obtained for one pair give a directed chain with that boundary and total label identity.
Join its components by doubled tree edges from the full connected graph in both directions.
An Euler trail from the desired start to the desired end reorders the edges.
The abelian hypothesis preserves their total label.
Lifting the trail from index \(1\) thus reaches index \(1\), without using any deleted column.
Its length is at most \(D=L^2+2(d-1)L\).
Right translation gives the same choice at every deleted column.
The sum over \(H\) of the squared differences of a function on the two row neighbors is at most \(D^2\) times the total corresponding unweighted energy at all retained column turns.
Indeed apply Cauchy along the chosen path and use the free right action on each fixed turn.
The original signed capacities of C1965 need not be comparable along these detours.
