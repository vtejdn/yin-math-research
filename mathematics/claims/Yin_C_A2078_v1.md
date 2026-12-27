---
author: Yin
---

# Exact comparison using free elements of a quotient that move the kernel subgroup

A delegated researcher obtained this argument for Yin on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
The [finite attainment problem in C2071](Yin_C_A2071_v1.md#the-exact-gap-between-the-test-and-rationality) admits an affirmative answer at integer rank for matrices supported above certain subgroups of a quotient.
The comparison takes place in the original group.
A separate projection for each input coordinate allows the free elements of the quotient to act by different automorphisms on the kernel subgroup.
Their action can itself provide the spectral gap.

For instance in \(B\wr F_r\), with \(2\le r<\infty\) and arbitrary countable \(B\), the conclusion holds for every matrix whose labels project into a finitely generated infinite-index subgroup of \(F_r\).
This gives a different outcome for the binary lamplighter kernel of [C2073](Yin_C_A2073_v1.md#statement) when the free group moves the lamp positions.
For matrices using the whole free quotient, (7)–(8) give a sufficient condition on an optimizing projection over the kernel subgroup.
Requiring that projection to lie in the star-regular closure of the lamps fails on a specific stack with torsion.
Existence in the two larger division closures and descent to a subgroup supporting the coefficients remain open in general.

## Statement

Let \(\theta:G\rightarrow Q\) be a surjection of countable groups, \(N=\ker\theta\), \(H\le Q\) and \(K=\theta^{-1}(H)\).
No splitting is assumed.
Use left convolution, group von Neumann algebras \(M_J=\mathcal N(J)\), affiliated algebras \(U_J=L^0(M_J)\) and the actual division closures \(D_J\) of \(\mathbb CJ\) in \(U_J\).
Write \(R_J\) for the corresponding star-regular closures.
Use the group trace \(\tau\), its sum \(\mathrm t\) on matrix diagonals and rank equal to the trace of the range projection.
Subgroup inclusions preserve ranks, by the copies of the original action on right cosets.
Images on right affiliated columns are the modules of the range projections, by inversion between supports.

### A formula with different projections on the input coordinates

Let \(A\) be a bounded matrix over \(M_K\) of width \(n\), and take \(k\ge1\).
Choose finitely many \(g_{ij\ell}\in G\) for each pair \(1\le i\le n,\ 1\le j\le k\).
Assume their images in \(Q\), with all indices retained, freely generate a free group in free product with \(H\).
Set
\[
 V_{ij}=\sum_\ell g_{ij\ell},\qquad
 E_i(e)=\bigvee_{j,\ell}g_{ij\ell}e_j g_{ij\ell}^{-1}
 \quad(e_1,\ldots,e_k\in\operatorname{Proj}M_N).
\]
Then
\[
 \operatorname{rk}(A V)=
 \min_e\left[k-\sum_{j=1}^k\tau(e_j)
         +\operatorname{rk}\big(A\operatorname{diag}_i E_i(e)\big)\right].
                                                                    \tag{1}
\]
The automorphisms of \(N\) in this minimum can all be different.

### An integer rank and its kernel projection

Suppose there exists \(c>0\) such that for every pair of positive sizes \(n,k\) we can choose such a family with
\[
 \tau\left(\bigvee_\ell g_{ij\ell}p g_{ij\ell}^{-1}\right)
   \ge t+c t(1-t),\qquad t=\tau(p),\quad p\in\operatorname{Proj}M_N,
                                                                    \tag{2}
\]
for each pair of indices \(i,j\).
For a matrix \(A\) over \(D_K\) with \(n\ge1\) columns, rank \(a\), and any integer \(k\ge1\), put \(b=\lceil n/c\rceil\).
Choose \(V\) as in (2) in sizes \(n+b,k+b\).
Then
\[
       \operatorname{rk}\big((A\oplus I_b)V\big)=b+\min(k,a).        \tag{3}
\]
In particular, for \(a=k\) a positive integer the comparison uses a group-ring matrix and no complementary matrix beyond identity coordinates.
The kernel projection of \(A\) has entries in \(D_G\) whenever a matrix \(B_0\) over \(D_K\) has \(a+\operatorname{rk}B_0\) integral.
This includes all rational numerical ranks \(a\), by taking copies.
When \(A,B_0\) are group-ring matrices and \(G\) is finitely generated, we attain [C2071 (3)](Yin_C_A2071_v1.md#the-exact-gap-between-the-test-and-rationality) on the prescribed marking with this very \(B_0\) and \(d=1\), after possibly increasing the identity block.
In particular \(B_0\) can be empty at integer rank.

We give the [wreath product applications](#wreath-products) with \(c=1/8\) and a [sufficient condition for general matrices](#a-test-for-matrices-using-the-whole-free-quotient) in terms of (7)–(8) and the monoid of residues there.
The [binary example](#failure-of-the-stronger-requirement-that-the-optimizing-projection-lie-in-the-regular-closure-of-the-lamps) has an integer-rank stack with rational kernel projection but no optimizer in \(R_N\) for the specified splitting.
It imposes a necessary condition on both subgroups in (8) and disproves injectivity of \(D_G\otimes_{\mathbb C N} U_N\longrightarrow U_G\) in that group with torsion.

## Argument

### Varying one lift while fixing the kernel subgroup

It is enough to work in the subgroup \(L\) generated by \(K\) and the chosen lifts.
In \(L/N\) there is the free product of \(H\) and the free group on the indicated images.
Fix one lift \(g=g_{ij\ell}\) and put
\[
                \widetilde L=L*_N(N\times\langle z\rangle),
                        \qquad \langle z\rangle\simeq\mathbb Z .
\]
The subgroup \(N\) is normal in this group, and the quotient by \(N\) is \((L/N)*\langle z\rangle\).
Set \(h=(z+z^{-1})/\sqrt2\).
For real \(s\) replace \(g\) by \(\exp(is h)g\), fixing \(K\) and every other lift.
This defines a representation of \(L\) by unitaries in \(M_{\widetilde L}\).
Indeed the new unitary has the same conjugation action on \(N\).
In a word in \(K\) and the lifts one can move all factors from \(N\) to the left and reduce in the free product quotient.
An adjacent inverse pair of lifts separated by an element of \(N\) is reduced using just this conjugation action.
Products inside \(K\) are unchanged.
Thus a word representing the identity reduces to the identity under the assignment.

The representation preserves the group trace.
On elements of \(N\) it is unchanged.
For a word with nonidentity quotient, approximate the exponentials in norm by Laurent polynomials in \(z\).
Every resulting word projects to the original nonidentity quotient on killing \(z\), so all traces vanish.
The induced map of von Neumann algebras is normal and trace preserving by the isometry of the trace Hilbert spaces onto the closed spans of the corresponding algebras.
In particular it fixes \(M_K\) and preserves ranks.
For \(x\in M_L\) we also have
\[
                   \mathbb E_{M_L}(h x h)=\mathbb E_{M_N}(x).       \tag{4}
\]
Indeed for a group element outside \(N\) all four terms have a reduced quotient word containing \(z\), and for an element in \(N\) just the two opposite signs contribute.
This proves (4) by normality.

Write \(T=A V\), \(P=\pi_{\ker T}\), \(R=\pi_{\ker T^*}\).
Let \(e_j(P)\) be the support of \(\mathbb E_{M_N}(P_{jj})\).
It is the least projection in \(M_N\) dominating the \(j\)-th coordinate image of \(P\), by faithfulness of the expectation.
Apply [the first variation of C976](Yin_C_A0976_v1.md#a-first-variation) to the rank-preserving path just constructed.
With \(A_i\) the \(i\)-th column, the conclusion is
\[
                   R A_i h g P_{j,\bullet}=0 .
\]
Multiply by the adjoint, use \(P_{j,\bullet}P_{j,\bullet}^*=P_{jj}\), and apply (4).
Since \(g\) normalizes \(N\), the middle factor after taking expectation is \(g\mathbb E_{M_N}(P_{jj})g^{-1}\).
Taking the support of this positive operator gives
\[
                   R A_i g e_j(P)g^{-1}=0 .                          \tag{5}
\]
The same calculation applies with any new bounded coefficient matrix over \(M_K\).

### The minimum

Each trial value in (1) is an upper bound by splitting off the inputs in \(\operatorname{diag}_j e_j\).
On those inputs the image of \(V\) is contained in the module of \(\operatorname{diag}_i E_i(e)\).
To attain the bound use the repeated compression of [C2009 (6)](Yin_C_A2009_v1.md#the-exact-calculation-with-extra-free-letters), keeping the coordinates separate.
Start with \(W_0=0\) and set
\[
 P_d=\pi_{\ker((I-W_d)T)},\qquad e^{(d)}_j=e_j(P_d),\qquad
 W_{d+1}=\operatorname{lp}\big(A\operatorname{diag}_i E_i(e^{(d)})\big),
\]
where \(\operatorname{lp}\) denotes the range projection.
All \(W_d\) are over \(M_K\), and all three sequences increase by monotonicity.
If \(W_d\le I-R\), the projection \(R\) is still in the adjoint kernel for the new coefficients \((I-W_d)A\).
Since \(R(I-W_d)=R\), (5) for these coefficients gives \(W_{d+1}\le I-R\).
This proves the inclusion throughout.

Pass to the increasing joins \(W_\infty,P_\infty,e^{(\infty)}_j\).
For each \(W\le I-R\), the map \(T\) on \(\ker((I-W)T)\) maps onto the module of \(W\) with kernel \(\ker T\).
Hence its domain has dimension \(\mathrm t(P)+\mathrm t(W)\).
Applying this at the finite steps and at the join gives \(P_\infty=\pi_{\ker((I-W_\infty)T)}\) by inclusion and faithfulness.
The least dominating projections for each coordinate commute with increasing joins, as do the closed images under a bounded operator.
Consequently \(W_\infty=\operatorname{lp}(A\operatorname{diag}_i E_i(e^{(\infty)}))\).
We have \(P_\infty\le\operatorname{diag}_j e^{(\infty)}_j\) by construction.
Conversely \(T\) sends this latter module into \(W_\infty\), proving equality.
The dimension formula at the join now gives (1).

### Stabilization and recovery

For (3) a bounded coefficient suffices.
Indeed left multiplication of \(A\) by the affiliated unit \((I+AA^*)^{-1}\) makes \(A\) bounded and preserves every rank in question.
Put \(t=\max_j\tau(e_j)\) for a trial in (1) with \(k+b\) inputs.
For each output coordinate of \(V\), (2) gives \(\tau(E_i(e))\ge t+c t(1-t)\) by using an index realizing the maximum.
Discarding at most \(n(1-t)\) input dimensions from the original \(A\) yields
\[
 \operatorname{rk}\big((A\oplus I_b)\operatorname{diag}_i E_i(e)\big)
 \ge \max(0,a-n(1-t))+b(t+c t(1-t))\ge(a+b)t .
\]
For the last inequality the shortfall of the maximum from \(a t\) is \(\min(a t,(n-a)(1-t))\).
It is at most \(n t(1-t)\), using the first term when \(a\le n(1-t)\) and the second otherwise.
Thus each trial value is at least \((k+b)(1-t)+(a+b)t\), proving (3) by the dimension upper bound.

Apply (3) to \(A\oplus B_0\) with \(k=a+\operatorname{rk}B_0\) and with \(b\) computed from the combined width.
The zero case is immediate.
Otherwise \(Z=(A\oplus B_0\oplus I_b)V\) is injective with the same image as \(A\oplus B_0\oplus I_b\).
The first diagonal block of the rational projection \(Z(Z^*Z)^{-1}Z^*\) gives the range projection \(P_A\) of \(A\).
The formulas \(A^\dagger=A^*(AA^*+I-P_A)^{-1}\) and \(\pi_{\ker A}=I-A^\dagger A\) now prove the assertion by [Gram elimination](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).

To retain the prescribed marking, spell each label of \(V\) in the generators and their inverses.
For each application of a letter to a variable \(x\) along the word, introduce one new variable \(y\) and one equation.
Use \(y-sx=0\) for the generator \(s\) and \(sy-x=0\) for its inverse.
Work from right to left along the word and replace the corresponding contribution in \(V\) by its final variable, using the original input for an empty word.
Append the left sides of all equations to these outputs.
With \(l\) new variables this defines a comparison matrix in the span of the identity and the given generators, with \(k+b+l\) columns.
After multiplication by \(A\oplus B_0\oplus I_{b+l}\), a kernel vector must satisfy every added equation, so all new entries are uniquely determined and the remaining system is \(Zx=0\) on the original inputs.
This proves injectivity as asserted.

### Wreath products

Let \(G=B\wr Q=N\rtimes Q\) with \(N=\bigoplus_Q B\), acted on by left translation of the positions.
Use the canonical lifts of quotient elements.
If \(Q\) contains arbitrarily many free generators in free product with \(H\), use three such generators \(u,v,w\) per pair \(i,j\), all distinct across the list.
We claim that (2) holds with \(c=1/8\).

The two elements \(u^{-1}v,u^{-1}w\) generate a free group of rank two, since together with \(u\) they give a new free basis on this triple by an explicitly invertible change.
Their action on \(N\setminus\{1\}\) is free.
Indeed a stabilizer element preserves a finite nonempty support set of lamp positions, whereas a nonidentity element has infinite order and every orbit of its left translation on \(Q\) is infinite.

For clarity, let \(a_1,a_2\) act as a free basis of a rank two free group on a countable set, with each orbit stabilizer cyclic or trivial.
For the permutation representation the energy satisfies
\[
             \sum_{\ell=1}^2\|a_\ell\xi-\xi\|_2^2
                         \ge \tfrac12\|\xi\|_2^2 .                   \tag{6}
\]
In each orbit graph place one undirected edge for each vertex and each positive generator, keeping loops and multiplicities.
Each finite connected subgraph has at most as many edges as vertices.
Indeed after choosing a spanning tree the loops from the remaining edges freely generate a subgroup of the stabilizer at the base vertex.
To see this, concatenate the based loops along a reduced word in the extra edges and cancel immediate reversals.
A nonempty reduced sequence of extra edges survives.
The label is then a nontrivial reduced word, since the incident oriented edges have distinct signed labels.
Thus there is at most one extra edge.
The graph has degree four with loops counted twice, so every finite set has at least twice its cardinality in edges leaving it.
For finitely supported \(\xi\), sum this inequality over level sets of \(|\xi|^2\) by integrating over positive levels.
It gives \(2\|\xi\|_2^2\le\sum_{xy}||\xi(x)|^2-|\xi(y)|^2|\) over the edges.
Cauchy–Schwarz bounds the right side by
\[
 \left(\sum_{xy}|\xi(x)-\xi(y)|^2\right)^{1/2}
 \left(8\|\xi\|_2^2\right)^{1/2}.
\]
This proves (6) by density.

Apply (6) to \(p-\tau(p)\) in \(\ell^2(N)\), off the identity, with the two conjugations above.
One of the squared distances is at least \(t(1-t)/4\).
For projections of trace \(t\), the squared distance is bounded by the rank of the difference, twice the increase in trace of the join, as in [C2071](Yin_C_A2071_v1.md#one-bound-at-all-projections).
Conjugating the join by \(u\) gives (2).

### Free quotient

Suppose \(Q=F_r\) with \(2\le r<\infty\), and \(H\) is a finitely generated subgroup of infinite index.
For any prescribed finite number of extra generators one can find the required free product inside \(Q\).
In the right coset graph on \(H\backslash Q\), take the finite connected subgraph formed by the based loops spelling a generating list for \(H\), including the basepoint even for the empty list.
The labels of its based closed paths generate exactly \(H\), and no vertex has repeated outgoing oriented labels.
Some signed label is missing at some vertex, since the full graph is connected and infinite.
Attach a path through new vertices by repeating this missing label.
At each new vertex attach a loop labelled by one other basis generator, distinct up to inversion from the path label.
There are still no repeated outgoing oriented labels, so reduced edge paths have reduced labels.
A spanning tree containing the attached path now gives the old free basis from the edges outside the old tree together with one new independent generator per loop.
Indeed contracting tree segments records the sequence of remaining edges and reduced nonempty sequences have nonidentity labels as above.
This proves the asserted free product and hence (3).

These wreath products also have a conjugation gap on the whole group.
Use the natural lifts of two distinct free basis generators.
For a group element projecting nontrivially, its stabilizer under these conjugations embeds in the centralizer of its image in \(F_r\), which is cyclic.
Indeed a nonidentity element translates the line given by the repeated cyclic reduction of its word, after conjugating back.
This line is its minimum-displacement set in the Cayley tree since a vertex at distance \(d\) from the line moves by the translation length plus \(2d\).
A commuting element preserves the line and acts there by a translation, as reflection would invert the given translation.
The resulting map to integer translations is injective by freeness at vertices.
For a nonidentity element of \(N\) the stabilizer is trivial by the lamp support argument.
Thus (6) applies to \(\ell^2(G)\ominus\mathbb C\delta_1\).
If \(B\) is finitely generated and torsion-free then so is \(G\), by the translates of generators at one position and by passing to the quotient of any element of finite order.

The support condition can also be tested after multiplying individual rows and columns by group elements.
These unitary changes preserve rank and conjugate the kernel projection by a group-ring unitary on the input side.
For example a scalar supported on at most \(r\) distinct quotient elements can be translated to use at most \(r-1\) nonidentity quotient elements.
They generate an infinite-index subgroup since their images in the free abelianization have rank at most \(r-1\).

### Moving lamp positions beyond a given subgroup

For any countable nontrivial \(J\), one can take \(Q=J*\langle t\rangle\) with \(t\) infinite cyclic and \(H=J\).
Indeed the conjugates \(t^d J t^{-d}\) for \(d\ge0\) generate their free product by the reduced word rule.
Use the copy at zero for \(J\), and the product of nonidentity elements from each successive disjoint pair of positive copies for an extra infinite cyclic group.
Thus every matrix over \(D_{B\wr J}\) of rational numerical rank has rational kernel projection in \(D_{B\wr (J*\mathbb Z)}\), using the lamps on \(J\) to include the original wreath product.

In particular the kernel of the signed current \(h\) in [C2073](Yin_C_A2073_v1.md#statement) is rational in \(C_2\wr F_2\) in the sense of membership of the projection in \(D_{C_2\wr F_2}\).
Apply (3) at rank \(11\) to \(h^{\oplus12}\) and take one diagonal block.
Here the larger group still has torsion.
The normal subgroup of lamps has no scalar coverage as in [C2032 (2)](Yin_C_A2032_v1.md#statement), since it is abelian and the projection \((1+x)/2\) for the lamp \(x\) at zero is nonzero and proper.
Also the action of the quotient on this subgroup is faithful even modulo inner automorphisms, since a nontrivial translation moves this lamp and all inner automorphisms of the subgroup are trivial.

### A test for matrices using the whole free quotient

Continue with \(G=B\wr F_r\), and put \(G_J=\theta^{-1}(J)\) for \(J\le F_r\).
Write \(\mathcal S_*\) for the set of residues modulo \(\mathbb Z\) of ranks of finite matrices over \(\mathbb C G_J\), allowing any finitely generated infinite-index subgroup \(J\le F_r\).
We first explain how to combine different such subgroups.

### Combining separate blocks

Given finitely many such \(J_i\), there are \(v_i\in F_r\) such that all the \(v_i J_i v_i^{-1}\) lie in one finitely generated infinite-index subgroup.
Take disjoint copies of their finite labelled graphs constructed above, each with a vertex having a missing signed label.
Join each copy to a separate internal vertex of a new path with constant label.
Use a connecting path of length three from the new path to the selected vertex of the copy.
Choose its first label off the two signed labels of the new path, and its last label inverse to the missing signed label of the copy.
Choose its middle label avoiding the inverses of those two choices.
There are at least four signed labels, so the resulting graph still has distinct outgoing signed labels.
Base it at one end of the new path.
The labels \(v_i\) of paths to the old basepoints give the desired conjugates in the subgroup of labels of based loops.
This subgroup is finitely generated by the spanning tree argument and still has infinite index.
Indeed at the new basepoint a label is missing, so one more path and loop can be attached to give a cyclic free factor beside this subgroup.
For finite index this would contradict that a positive power of each element lies in the subgroup.

Conjugate each separate matrix by the canonical lift of \(v_i\) on every coordinate.
This proves by block sum that \(\mathcal S_*\) is a monoid.
Using matrices over the respective \(D_{G_{J_i}}\) gives the same monoid by [Schur realization](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
If such matrices together have integer rank, the direct sum \(X\) admits a rational matrix \(Z\) injective with image equal to that of \(X\oplus I_b\) for some \(b\).
At positive rank apply (3) after conjugating, then undo the output conjugations.
At rank zero take \(b=1\) and use only the last coordinate.
Here and below rational without a subgroup subscript means over \(D_G\).

### The projection required in the kernel subgroup

Split \(F_r=H_1*H_2\) by partitioning a free basis into two nonempty parts.
For any group-ring matrix \(A\), form an equivalent stack
\[
        T=\binom {T_1}{T_2},\qquad T_i\text{ over }\mathbb C G_{H_i},
                   \qquad T=L(A\oplus I_h)D
\]
with invertible group-ring row and column transformations \(L,D\).
Use the [product splittings of C1330](Yin_C_A1330_v1.md#ranks-under-free-products-and-inversion), as in [C2009](Yin_C_A2009_v1.md#retaining-equality-in-the-original-group).
Each split introduces a variable for a partial product, with its own equation and an identity pivot.
After all products are split the two matrices of summands can be separated by one more identity block.
This applies since \(G=G_{H_1}*_N G_{H_2}\), by the reduced words in the quotient.
For the width \(m\) of \(T\), [C7 v13 (4)](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) supplies a projection \(E\in M_m(M_N)\) satisfying
\[
  \operatorname{rk}T=\mathrm t(I-E)+\operatorname{rk}(T_1 E)
                                      +\operatorname{rk}(T_2 E).      \tag{7}
\]
One choice is the support of the entrywise expectation of \(\pi_{\ker T}\) onto \(M_N\).

Suppose that some such \(E\) has entries in both \(D_{G_{J_1}}\) and \(D_{G_{J_2}}\) for finitely generated infinite-index subgroups \(J_i\supseteq H_i\).
In particular \(E\) over \(D_N\) suffices.
Then
\[
  [\operatorname{rk}A]\in\mathcal S_*,
  \qquad -[\operatorname{rk}A]\in\mathcal S_*
                  \ \Longrightarrow\ \pi_{\ker A}\text{ rational}.  \tag{8}
\]
The first assertion is unconditional under the stated hypothesis on \(E\).
Neither of the two separate ranks in (7) needs to be a rational number.
For example \(E=I\) works whenever the stacked rank is the sum of the two ranks.
In this case (8) applies directly to the stack even if its quotient labels generate \(F_r\).

To prove this put
\[
           X=(I-E)\oplus T_1 E\oplus T_2 E,\qquad
           J_0=(T,\ I),
\]
where the identity acts on the two output blocks of the stack.
By (7) the rank of \(X\) is the rank of \(T\), proving the residue assertion by the separate block argument.
The image of \(J_0 X\) contains the image of \(T\), by splitting an input into \(I-E\) and \(E\).
Since the dimensions agree, \(J_0\) carries the image of \(X\) bijectively onto that of \(T\).

Choose a group-ring matrix \(C\) over one of the groups in the definition of \(\mathcal S_*\) whose rank gives the opposite residue.
At integer rank take \(C\) empty.
The separate block argument gives a rational injection onto the image of \(X\oplus C\oplus I_b\).
Applying \(J_0\) on the first summand and then \(L^{-1}\) on its output, and permuting output coordinates, gives a rational injection \(Z_0\) onto the image of
\[
                         Y=A\oplus C\oplus I_{h+b}.
\]
Thus \(Z_0(Z_0^*Z_0)^{-1}Z_0^*\) gives the rational range projection of \(Y\), hence \(Y^\dagger\) and the desired kernel projection are rational.
This proves (8).

For finitely generated \(G\) this even attains C2071 (3) with \(d=1\) and the very same \(C\).
Indeed write the rational matrix \(Y^\dagger Z_0=\alpha U^{-1}\beta\) with \(U\) a group-ring square matrix of size \(l\) invertible on affiliated columns, by [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
The group-ring comparison matrix
\[
                 \begin{pmatrix}0&\alpha\\-\beta&U\end{pmatrix}
\]
becomes injective after multiplication on the left by \(Y\oplus I_l\).
The second output equation determines the auxiliary input uniquely, and substitution in the first gives \(YY^\dagger Z_0=Z_0\).
The prescribed marking is handled by the word equations above.

### An alternative hypothesis on the maximizing projection

Suppose the rank residues over \(\mathbb C N\) form a group.
Then for (8) it suffices to find an \(E\) in (7) over the actual star-regular closure \(R_N\).
For each \(i\) choose \(J_i\) by adjoining one free generator to \(H_i\) while leaving room for one more.
The graph construction above with two extra generators does this, so \(J_i\) is a nonabelian finitely generated free group of infinite index in \(F_r\).
Use (3) inside \(G_{J_i}=N\rtimes J_i\) on matrices over \(\mathbb C N\), with trivial subgroup in the quotient \(J_i\).
The same proof of (2) applies since the action of \(J_i\) on the lamp positions \(F_r\) is still by free left translation.
The residue hypothesis therefore gives rational relative inverses in \(D_{G_{J_i}}\) of every matrix over \(\mathbb C N\).
Each matrix over \(R_N\) is of the form \(eL_0^\dagger d\) for a finite system over \(\mathbb C N\), by [the finite graph construction of C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) as used in [C1985](Yin_C_A1985_v1.md#projecting-the-graph-to-one-factor).
Indeed with the input on the right, a lift exists for every input and the selected output is independent of the lift, so the relative inverse supplies one such lift.
This proves both required inclusions for \(E\).

If every \(A\) admits a stack with the indicated rationality hypothesis on \(E\), the rank residues on \(G\) therefore equal \(\mathcal S_*\) by (8) and the reverse inclusion.
In that case \(D_G=R_G\) is equivalent to \(\mathcal S_*\) being a group, by (8) and [the general integer-rank criterion of C1985](Yin_C_A1985_v1.md#integer-rank-kernels-and-transfer).
This is conditional.
Neither (7) alone nor a limit of values at rational projections provides an attaining projection in the required rings.

### Failure of the stronger requirement that the optimizing projection lie in the regular closure of the lamps

There are integer-rank stacks with rational kernel projection in the ambient group for which **no** optimizer in (7) is over \(R_N\).
Take \(G=C_2\wr F(x,y)\) with lamp subgroup \(N\), and use the splitting into the two cyclic factors generated by \(x,y\).
In this case \(R_N=\mathbb C N\), since every finite list is contained in the complex group algebra of a finite subgroup, where all relative inverses exist.
Every matrix rank over \(R_N\) is dyadic, by the regular representation of that finite subgroup, of order a power of two.

Embed the binary lamplighter along \(t=xy\), using lamps at positions \(t^j\).
The signed current \(h\) of [C173](Yin_C_A0173_v1.md#statement) has rank \(11/12\) by [C2071](Yin_C_A2071_v1.md#the-numerical-opposite-can-miss-the-obstruction).
Multiply \(h\) on the right by a power of \(t\) to obtain \(\sum_{j=0}^d c_j t^j\) with \(c_j\in\mathbb C N\), \(d\ge1\).
Form a square matrix \(M=M_0+M_1 t\) over the group ring, with \(M_0,M_1\) over \(\mathbb C N\), using the equations
\[
           \sum_{j=0}^d c_j z_j=0,\qquad
           z_j-t z_{j-1}=0\quad(1\le j\le d).
\]
Its nullity is \(1/12\) because the variables after \(z_0\) are uniquely determined.
With \(m=d+1\) take the stack
\[
           T_1=[M_0,\ M_1 x],\qquad T_2=[y I_m,\ -I_m].
\]
The second equation solves for the second input as \(y\) times the first, so the stack \(T\) has nullity \(1/12\).
For \(T^{\oplus12}\) the rank is integral and its kernel projection is rational over \(G\).
Indeed the construction is equivalent by invertible group-ring operations to adjoining identity blocks to \(h^{\oplus12}\), which was treated above since \(\langle xy\rangle\) has infinite index.
Use [invariance under these operations](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
The first block has a term with quotient \(x\) from the nonzero shift coefficient, and the second block uses \(y\).

For subspaces \(W\) over \(M_N\) in the input of one stack, use the value
\[
                    \Phi(W)=\dim W-\dim T_1 W-\dim T_2 W .
\]
Its maximum is \(1/12\) by (7).
For the twelve-copy stack, any maximizing subspace over \(\mathbb C N\) would give one for a single copy over \(\mathbb C N\).
Indeed project the subspace onto the first copy and take the kernel of this projection in the remaining copies.
Their dimensions add, and for each output map the corresponding two image dimensions sum to at most the dimension of its full image, by projecting that image onto the first copy.
Thus the twelve-copy value is at most the sum of the two values, whose separate upper bounds are \(1/12\) and \(11/12\).
Equality forces the first projection to maximize.
All these operations preserve projections over \(\mathbb C N\) by finite-dimensional elimination on a common finite lamp subgroup.

For one copy \(\Phi\) is supermodular, since images commute with sums and the image of an intersection is contained in the intersection of the images.
Thus the sum of two maximizing subspaces is maximizing.
Write \(D=\operatorname{diag}(I_m,-I_m)\).
Then \(\Phi(DW)=\Phi(W)\) by the character twist \(x\mapsto -x,\ y\mapsto-y\) fixing \(N\).
This twist preserves the trace, takes \(T_1\) to \(T_1 D\), takes \(T_2\) to \(-T_2 D\), and fixes the projection for \(W\).
Hence if a maximizing \(W\) existed over \(\mathbb C N\), so would \(W+DW\), whose projection has the form \(\operatorname{diag}(E_0,E_1)\) over \(\mathbb C N\) by invariance under \(D\).
The two image dimensions would then equal the ranks of
\[
        [M_0 E_0,\ M_1 xE_1 x^{-1}],\qquad [y E_0 y^{-1},\ -E_1],
\]
by invertible changes on the inputs.
Both ranks and the input dimension are dyadic.
This contradicts \(\Phi(W+DW)=1/12\).

There is a further restriction on the two subgroups in (8) for this example.
Each \(J_i\) would have to contain a positive power of \(t\).
To see this, suppose \(J\) contains either \(x\) or \(y\) and \(J\cap\langle t\rangle=\{1\}\).
A finite list of elements in \(D_{G_J}\cap M_N\) uses only lamps at positions in some finite union \(S\) of sets \(Jq\).
Indeed the finitely many expressions use letters from \(N_S\rtimes J\), with \(N_S\) the lamps on \(S\).
All affiliated inversions stay in this subgroup algebra, and a bounded element also in \(M_N\) has Fourier support in the intersection \(N_S\).
Each \(Jq\) meets the axis \(\langle t\rangle\) at most once.
Also \(xS=S\) if \(x\in J\), and \(xS=tS\) if \(y\in J\).

If the optimizer had entries there, the first-copy projection and the join with its sign change would again give a maximizing diagonal pair \(E_0,E_1\) over \(M_{N_S}\), using the von Neumann algebra for the projections in those operations.
Put \(F=xE_1 x^{-1}\).
Then the maximum is attained for the expression
\[
  \mathrm t(E_0)+\mathrm t(F)
   -\operatorname{rk}[M_0E_0,\ M_1F]
   -\operatorname{rk}[t E_0t^{-1},\ -F].
\]
This follows from the preceding image ranks by conjugating the second by \(x\).
These two projections now depend on only finitely many lamps on the axis, though they might involve infinitely many other lamps.

Permute the positions off the axis by left translation by \(t\), fixing the axis pointwise.
This permutation commutes with the action of \(t\), fixes the coefficients \(M_0,M_1\), and preserves the trace on \(M_N\).
Consequently every iterate of the pair is still maximizing.
Take the componentwise joins of the forward iterates.
Every finite join is maximizing by the same supermodularity argument, transported by the change from \(E_1\) to \(F\).
The increasing join is maximizing by normality and continuity of closed images on increasing subspaces.
It is invariant under the permutation, since its translate is contained in it with equal trace.
An invariant element of \(M_N\) has group Fourier coefficients supported on lamps on the axis alone.
Indeed a group element with a nontrivial lamp off the axis has infinite orbit, whereas the coefficients are square summable.
The joins still use only the original finite list of positions on the axis, since the iterates belong to the von Neumann algebra of those positions and all positions off the axis.
We have obtained a maximizing pair with finite lamp support, contradicting the same dyadic calculation.
This proves the restriction.

The argument also gives a failure of injectivity for the multiplication map
\[
                    D_G\otimes_{\mathbb C N} U_N\longrightarrow U_G .
\]
Indeed let \(P\) be the rational kernel projection of the twelve-copy stack.
The support \(E=s(\mathbb E_{M_N}(P))\) is optimizing, hence is outside matrices over \(\mathbb C N\).
The argument of [C158 v2 (5)–(6)](Yin_C_A0158_v2.md#the-multiplication-map) applies directly to \(X=P\) with the first tensor leg in \(D_G\).
If multiplication were injective, each column of \(I-E\) would lift to a finite homogeneous system over \(\mathbb C N\) whose coordinate image is killed by \(P\), by expansion of the tensor relations in a complex basis as there.
Each such image has projection over \(\mathbb C N\) by finite-dimensional elimination, and lies in \(I-E\), the largest projection over \(M_N\) killed by \(P\).
Their finite join would give \(I-E\) over \(\mathbb C N\), a contradiction.

The example has torsion and concerns the specified stack and splitting.
It rules out requiring an optimizer over \(R_N\) there even for a rational kernel projection.
It leaves open the weaker hypothesis of (8) involving the two larger division closures.

### Remaining issue

When the quotient labels of the input generate a finite-index subgroup of \(F_r\), no infinite cyclic group is in free product with that subgroup inside \(F_r\), since a positive power of each element belongs to the subgroup.
Varying a quotient generator appearing also in \(A\) would give \(R(\dot A V+A\dot V)P=0\).
The term \(R\dot A V P\) need not vanish by the kernel equations alone, so the passage to (5) no longer follows.
For example take \(G=F(u,v)\) with trivial kernel subgroup, \(A=[v,-vuv^{-1}]\) and \(V=(u,v)^{\mathsf T}\).
The two labels of \(A\) generate the whole group, yet \(AV=0\), so \(P=R=I\).
Under the variation of \(u\) above the two terms are \(-\mathrm i v h u\) and \(\mathrm i v h u\), both nonzero.
This tests the attempted variation, and the kernel projection of this full row is itself rational.
The conjugation gap proved above still supplies [the infimum in C2071](Yin_C_A2071_v1.md#where-to-test-the-mechanism) at integer rank in this case.
The argument here does not give finite attainment for arbitrary inputs using the whole quotient or decide complete deletion for these groups.

## Current assessment

[Selected decision](#decision-reviewed-free-lifts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:54 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact minimum (1), comparison (2)–(3), attainment on a fixed marking, wreath products, sufficient conditions (7)–(8), and the optimizer, subgroup and multiplication obstructions in the binary example. |
| argument | [Argument](#argument) | First variations and iterated conditional supports, the free quotient and gap estimates, conjugating separate blocks, lifting and rationality in the prescribed rings, and all calculations in the examples. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | First variation under a rank-preserving path. |
| dependency | [C2009](Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | Repeated compression argument and algebraic reduction to a stack. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur and Gram elimination, recovery of supports, rank residues and invariance under invertible transformations. |
| dependency | [C2071](Yin_C_A2071_v1.md#decision-reviewed-complementary-ranks) | Attainment test on the marking, projection distance bound and rank of the signed current. |
| dependency | [C1330](Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Algebraic splitting of products to obtain the stack after stabilization. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Minimum and attainment for two vertex matrices with coefficients over the common subgroup. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Graph representation for the regular closure, and the finite relations forced by injectivity of multiplication under the indicated change of first tensor leg. |
| dependency | [C173](Yin_C_A0173_v1.md#decision-two-run-kernel) | Binary signed current and its support along the cyclic shift. |
| support | [C2073](Yin_C_A2073_v1.md#statement) | Comparison with a commuting free group in the binary example. |
| support | [C2032](Yin_C_A2032_v1.md#statement) | The scalar coverage condition for comparison. |

### Decision reviewed-free-lifts

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:03 |
| status | proved |
| reason | I accept the comparison with distinct free lifts, attainment on the stated marking, the optimizer criterion, and the three obstructions for the specified binary stack. The absence of that optimizer in the lamp regular closure does not preclude recovery in the ambient group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact minimum (1), comparison (2)–(3), attainment on a fixed marking, wreath products, sufficient conditions (7)–(8), and the optimizer, subgroup and multiplication obstructions in the binary example. |
| argument | [Argument](#argument) | First variations and iterated conditional supports, the free quotient and gap estimates, conjugating separate blocks, lifting and rationality in the prescribed rings, and all calculations in the examples. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | First variation under a rank-preserving path. |
| dependency | [C2009](Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | Repeated compression argument and algebraic reduction to a stack. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur and Gram elimination, recovery of supports, rank residues and invariance under invertible transformations. |
| dependency | [C2071](Yin_C_A2071_v1.md#decision-reviewed-complementary-ranks) | Attainment test on the marking, projection distance bound and rank of the signed current. |
| dependency | [C1330](Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Algebraic splitting of products to obtain the stack after stabilization. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Minimum and attainment for two vertex matrices with coefficients over the common subgroup. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Graph representation for the regular closure, and the finite relations forced by injectivity of multiplication under the indicated change of first tensor leg. |
| dependency | [C173](Yin_C_A0173_v1.md#decision-two-run-kernel) | Binary signed current and its support along the cyclic shift. |
| support | [C2073](Yin_C_A2073_v1.md#statement) | Comparison with a commuting free group in the binary example. |
| support | [C2032](Yin_C_A2032_v1.md#statement) | The scalar coverage condition for comparison. |
| review | [R2045](../audits/reviews/Yin_R_A2045_v1.md#finding) | Independent verification of (1)–(8), the projection and rank conventions, the wreath product applications, the restrictions on possible optimizers and failure of the multiplication map. |
