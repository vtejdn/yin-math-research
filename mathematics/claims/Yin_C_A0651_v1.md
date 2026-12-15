---
author: Yin
---

# Faithful ranks on a common quotient and regular dimensions on finite subgroups

For [A0008](../tasks/Yin_T_A0008_v2.md#contract) and [S37](../strategies/Yin_S_A0037.md#direct-powers-before-the-finite-attachments), consider the group before the stable letters in [JZ26](../audits/literature/JZ26/Yin_U001.md#the-group-before-the-stable-letters).
A delegated researcher and the main researcher for Yin developed this argument on 15 December 2026 UTC.
The main researcher suggested the diagonal convolution test.
The delegate obtained the projective argument, the stronger kernel test using induced representations and the alternating sum for faithful ranks.
The main researcher extended the argument to arbitrary groups and approximate representations, including those over the resulting quotient.

## Statement

Let \(p\) be prime and \(G\) any group.
Suppose
\[
  \mathbb F_p[G^n]\text{ is stably finite for every }n\ge1.                \tag{1}
\]
Put \(k=\overline{\mathbb F}_p\) and \(R=kG\).
A state on \(K_0(A)\) for a unital ring \(A\) is a real additive function on classes of finitely generated projective right \(A\)-modules, nonnegative on such modules and equal to one on \(A\).
All uses of a matrix idempotent as a module refer to its image on columns, and \(\boxtimes\) denotes the external tensor product over \(k\).

Use [C650](Yin_C_A0650_v1.md#statement) for Sylvester matrix ranks, symmetry, consistency and multiplicativity under external tensor products.
Faithfulness means that each nonzero matrix has positive rank.

There exists a normal subgroup \(H\triangleleft G\) with the following simultaneous properties.
Write \(Q=G/H\).

1. The algebras \(k[Q^n]\) have a symmetric consistent multiplicative family \(f_n\) of faithful Sylvester matrix ranks.
   In particular all these rings are stably finite.
   On every idempotent over every finite subgroup of \(Q^n\) the rank equals its normalized regular dimension over \(k\).
   Thus on the original powers we obtain ranks by pullback, with the value at any idempotent \(a\in M_d(kB)\), \(B\le G^n\) finite, equal to
   \[
        \frac{\dim_k \bar a\, (k\bar B)^d}{|\bar B|},
        \qquad
        \bar B=\operatorname{im}\bigl(B\longrightarrow (G/H)^n\bigr),         \tag{2}
   \]
   where \(\bar a\) is the image in \(M_d(k\bar B)\).
2. Given a nontrivial normal subgroup \(D\) of \(G\) generated **as a group** by a finite list \(g_1,\ldots,g_b\) of elements of order prime to \(p\), one can require \(D\not\subseteq H\).
   This choice concerns one specified \(D\).
   In particular \(Q\ne1\) if we apply this with \(D=G\ne1\).
3. For every subgroup \(U\le G\) of finite index, \(H\subseteq U\) and every homomorphism
   \[
                   U\longrightarrow\operatorname{GL}_d(k[Q^n])
   \]
   kills \(H\), for all \(d,n\ge1\).
   Thus every homomorphism \(U\to G\) sends \(H\) into \(H\).
   Even the following approximate statement holds.
   For \(u\in H\), maps \(S:U\to M_d(k[Q^n])\) with \(S(1)=I_d\) satisfy
   \[
                  d^{-1}f_n(S(u)-I_d)\longrightarrow0
   \]
   whenever \(d^{-1}f_n(S(xy)-S(x)S(y))\longrightarrow0\) for each pair \(x,y\in U\).
   The ranks apply to the individual maps, allowing both \(n,d\) to vary along an arbitrary net.
   This includes ordinary matrices over \(k\) with normalized matrix rank.

There is also a proof using projective states alone of the value (2) for some \(H\) with property 2 and the virtual endomorphism conclusion in 3.
It does not require the extension of states to ranks.

## Argument

### Detecting a specified subgroup

Assume (1).
Every finite matrix relation and a nonzero entry witnessing a one-sided failure over \(k[G^n]\) would already be defined over a finite extension of \(\mathbb F_p\).
Representing its elements by multiplication matrices in a basis over \(\mathbb F_p\) preserves the failure in the enlarged matrix size.
Thus all \(A_n=k[G^n]\) are stably finite.

Use the notation
\[
        s_g=1-|\langle g\rangle|^{-1}\sum_{x\in\langle g\rangle}x
\]
for a finite cyclic subgroup of order prime to \(p\).
For the specified nontrivial normal subgroup \(D=\langle g_1,\ldots,g_b\rangle\), let
\[
        I=\ker(kG\to k[G/D]),\qquad E=\bigoplus_i s_{g_i}R .
\]
This ideal is the sum of the right ideals \((g_i-1)R=s_{g_i}R\).
Indeed \(xy-1=(x-1)y+(y-1)\) and \(g_i^{-1}-1=-(g_i-1)g_i^{-1}\) generate every \(x-1\) for \(x\in D\).
Differences of elements in the same coset span the kernel.
The equality for each generator follows by telescoping the average in \(s_{g_i}\) and using \(s_{g_i}(g_i-1)=g_i-1\).
Thus the sum map is onto \(I\) and \(E=EI\) by idempotence.
Without a specified subgroup take \(E=I=R\).
By [C650, assertion 3](Yin_C_A0650_v1.md#decision-reviewed-tensor-ranks) applied to \(R\), obtain a symmetric consistent multiplicative family \(r_n\) on the rings \(A_n\).
In the specified case,
\[
                          \sum_i r_1(s_{g_i})\ge1 .
\]
Indeed \(A_n\) is the external tensor power on the group bases.

### Families obtained from matrices over the original powers

For \(b,d\ge1\) and **any** function \(T:G\to M_d(A_b)\) with \(T(1)=I_d\), let
\[
   T^{[n]}: k[G^n]\to M_{d^n}(A_{bn}),\qquad
   (x_1,\ldots,x_n)\mapsto T(x_1)\boxtimes\cdots\boxtimes T(x_n)
\]
be the linear extension.
Evaluate rectangular matrices entrywise, reading the results as block matrices, and set
\[
            F^T_n(X)=d^{-n} r_{bn}(T^{[n]}(X)),\qquad
            e_T(x,y)=d^{-1}r_b(T(xy)-T(x)T(y)).
\]
For each \(T\) the functions \(F^T_n\) are symmetric in group coordinates, consistent and multiplicative on external products.
For example an extra trivial coordinate tensors the image with \(I_d\), whose rank is \(d\).
The block permutations in products and in symmetry preserve rank by the product bound and their inverses.
The functions have the size bounds for a normalized rank.
They need not satisfy the product inequality on matrices over the input ring.

Take all pointwise limits \(F\) of these families along nets for which all \(e_T(x,y)\to0\).
Equivalently take the closure of the pairs \((F^T,e_T)\) in the product of closed size intervals and take the section with error zero.
This gives a compact set \(\mathcal K\) by [the compactness argument of C650](Yin_C_A0650_v1.md#choice-and-compactness).
It contains \(r\) by using \(T(x)=x\), and also the ranks from the augmentation.

Each \(F\in\mathcal K\) is a symmetric consistent multiplicative family of Sylvester ranks.
For the product inequality use
\[
                    r(Y+Z)\le r(Y)+r(Z)
\]
for any Sylvester rank, by factoring through \(\operatorname{diag}(Y,Z)\).
It gives \(|r(Y)-r(Z)|\le r(Y-Z)\).
For two group basis elements in \(G^n\) telescope the difference between the two images of their product, formed before and after applying \(T^{[n]}\).
Each of the \(n\) errors is bounded in normalized rank by its one-coordinate error, by multiplicativity and the size bound.
For fixed input matrices the normalized rank of the product error still tends to zero, by summing over the finitely many basis terms and entries.
The product inequality follows in the limit.
The other axioms use only linear substitutions, triangular blocks and size normalization, hence hold already before the limit.

Put
\[
              H=\bigcap_{F\in\mathcal K}\{g:F_1(g-1)=0\}.
\]
The scalar entries of rank zero for any Sylvester rank form a proper two-sided ideal by the sum and product inequalities.
A matrix has rank zero exactly when all its entries do, by testing entries and then summing elementary matrices.
Adding a matrix of rank zero does not change rank.
Thus the displayed sets are normal subgroups.
If \(D\subseteq H\), all the \(s_{g_i}\) have zero \(r_1\) value, a contradiction.
For each \(F\) the zero rank ideal in degree \(n\) contains the kernel of \(A_n\to k[Q^n]\), since it contains every coordinate difference for \(h\in H\), by consistency and symmetry.
These differences generate the kernel by telescoping in the direct product and taking differences within each coset.
Hence every family in \(\mathcal K\) descends to these quotient algebras.

### Combining a finite list

Fix \(F^1,\ldots,F^a\in\mathcal K\) and a repetition number \(m\ge1\).
Use \(am\) slots for one input, with \(m\) copies of the family \(F^i\) for each \(i\).
We explain the joint rank used in these slots, since only ranks on disjoint factors are prescribed.

Choose approximating \(T_i\) for each \(F^i\) as above, tending simultaneously to their specified limits with errors tending to zero.
For an ordered finite list of slots with indices \(i_1,\ldots,i_j\), use the linear extension of
\[
     (x_1,\ldots,x_j)\mapsto
          T_{i_1}(x_1)\boxtimes\cdots\boxtimes T_{i_j}(x_j)
\]
and normalize \(r_{\sum b_{i_l}}\) by \(\prod d_{i_l}\).
Take a common cluster point for all these lists and matrices.
It gives Sylvester ranks on the corresponding algebras of products of \(Q\) by exactly the previous error and kernel arguments.
The one-slot restrictions are the given \(F^i_1\).
Permutation of positions together with their indices preserves the evaluations.
The joint ranks are multiplicative on arbitrary external products on disjoint lists, since this identity holds at each approximation by the corresponding property of \(r\).

For each of \(n\) input coordinates \(g\) use the tuple of slots
\[
                (g^{\varepsilon_{ij}})_{1\le i\le a,\ 1\le j\le m}
\]
with independent fair bits in every slot and every coordinate.
These are group homomorphisms for fixed bits.
Use the joint rank above on the \(nam\) positions and average over the bits.
The resulting family \(f^{\mathcal L,m}\), where \(\mathcal L\) is the chosen list, lies in \(\mathcal K\) when pulled back to \(G\).
In fact at the approximation stage use for a single \(T\) the block direct sum over all bit strings of
\[
                      \boxtimes_{i,j} T_i(g^{\varepsilon_{ij}}).
\]
Its normalized error is bounded by the sum of the \(am\) slot errors.
Its \(n\)-fold construction is, after reordering, a direct sum over independent strings, one per input coordinate.
Additivity and normalization give exactly the uniform average at that stage.
Taking the joint limit proves the assertion.

Take a cluster point \(f\) along the directed set of nonempty finite subsets \(\mathcal L\) of \(\mathcal K\) and integers \(m\to\infty\), ordered by inclusion and increasing \(m\).
Fix any ordering of each subset and one such joint family for it.
Use the same notation \(f_n\) after descent to \(k[Q^n]\).
Cluster points here and below are taken in the intersection of closures of all tails.

### Faithfulness

The tensor differences used here adapt [Arzhantseva and Păunescu, Theorem 7.4 and Claim 7.5](../literature/pdf/AP17.pdf#page=16) and the finite version in [C473 (5)](Yin_C_A0473_v1.md#separating-one-quotient-value).
In (3) on p. 18 of that manuscript the middle factor of the third tensor must be \(\Theta(u_3)\) by the definition of the third tensor power and the cancellation leading to (5).
We need a bound uniform in every additional slot and simultaneous across the powers of the quotient.

Let \(x=\sum_{i=1}^t c_i \bar g_i\in k[Q^n]\) with pairwise distinct \(\bar g_i\), representatives \(g_i\in G^n\) and \(c_i\ne0\).
For each \(i>1\) choose a coordinate \(a_i\) and \(F^{l_i}\in\mathcal K\) so that
\[
     D_i=\bar g_{1,a_i}-\bar g_{i,a_i},\qquad F^{l_i}_1(D_i)>0 .
\]
This follows from the definition of \(H\) and invariance under invertible multipliers.
On a tail all these families occur and \(m\ge t\).
Choose distinct slots for \(i>1\) with the prescribed indices in the prescribed coordinates.
Fix all other bits.
For \(S\subseteq\{2,\ldots,t\}\) let \(X_S\) be the image of \(x\) on the slots when the designated bits are one exactly on \(S\).
Multiply on the right by the invertible tensor \(U_S\) inserting \(\bar g_{i,a_i}\) in each of the designated slots \(i\notin S\) and units elsewhere.
Then, placing the designated slots first,
\[
             \sum_S (-1)^{t-1-|S|}X_S U_S
               = c_1\left(\bigotimes_{i=2}^{t}D_i\right)\otimes W,          \tag{15}
\]
where \(W\) is the invertible group basis element contributed by the first term in the remaining slots.
Indeed in the contribution of term \(j\) the designated position for \(i\) has the difference \(\bar g_{j,a_i}-\bar g_{i,a_i}\), which vanishes for \(i=j>1\).
The sum bound, multiplicativity on disjoint lists and averaging over all bits give
\[
                  f^{\mathcal L,m}_n(x)\ge
                     2^{1-t}\prod_{i=2}^t F^{l_i}_1(D_i)>0.               \tag{16}
\]
The empty product is one.
The bound persists in the limit.
A nonzero matrix has a nonzero entry, proving faithfulness in every degree.
A one-sided inverse makes the reverse product an idempotent of full rank, since the identity factors through it.
Its complementary idempotent has rank zero and hence is zero.
Here and below rank is additive on orthogonal idempotents because the image of their sum is the direct sum of their images.
Isomorphic images of matrix idempotents have equal ranks by the product bound applied to the two split factorizations.
This proves stable finiteness.

### Finite subgroups of the quotient

Let \(C\le Q^n\) be finite cyclic of order prime to \(p\).
For a character \(\chi:C\to k^\times\) put
\[
                        e_\chi=|C|^{-1}\sum_{x\in C}\chi(x)^{-1}x .
\]
These orthogonal idempotents sum to one by finite geometric series.
For each coordinate projection \(\pi:C\to Q\) and family \(F^i\) use the probability distribution on \(\widehat C\) giving \(\chi\) the mass \(F^i_1(\pi(e_\chi))\), with linear extension of \(\pi\).
The common kernel of the positive characters in this distribution is exactly
\[
                        \{x\in C:F^i_1(\pi(x)-1)=0\}.
\]
Indeed \((x-1)e_\chi=(\chi(x)-1)e_\chi\) gives one inclusion by the product bound, and expanding \(x-1\) gives the other by the sum bound.

For \(f^{\mathcal L,m}_n\) the character distribution on \(C\) is the convolution of all these laws, one per slot, each first averaged equally with the point mass at the trivial character.
To see this expand the image of \(e_\chi\) in external products of the coordinate idempotents.
In an active slot the expansion of a group element uses its character as eigenvalue, and an inactive slot contributes the trivial eigenvalue one.
The coefficient of a product of idempotents is one exactly when the selected characters multiply to \(\chi\), and zero otherwise by finite summation.
Additivity on orthogonal idempotents, multiplicativity on disjoint lists and independence of the bits give the formula.

By definition of \(H\), the common kernel over all coordinates and families is trivial.
Since \(C\) is finite, some fixed finite list already suffices.
The convolution for these indices with one repetition contains the identity in its support and the support generates \(\widehat C\), since a proper subgroup of this cyclic dual has nontrivial annihilator and each separate character of positive mass can occur alone.
Some convolution power is positive at every character, by finiteness and padding with copies of the identity.
That power contains a positive multiple of uniform probability as a summand.
Convolving repeatedly preserves that part and decreases the remaining mass geometrically.
Convolution with any additional laws preserves uniform probability.
Thus \(f_n(e_\chi)=1/|C|\), as in the regular representation.

### From cyclic idempotents to all finite groups

Here is a direct verification that the preceding tests suffice even when \(p\mid |B|\).
Set \(A=kB\) for a finite group \(B\) and take one representative \(S_i\) of each isomorphism class of simple left \(A\)-modules.
Every such module is a quotient of the finite dimensional regular module and occurs among its composition factors.
For a matrix idempotent \(a\in M_d(A)\) put
\[
                         v(a)=(\dim_k a S_i^d)_i .
\]
These integers are additive in the projective right module because \(a A^d\otimes_A S_i\cong a S_i^d\).

The map \(A\to\prod_i\operatorname{End}_k(S_i)\) is surjective.
Indeed, for each \(i\) choose a basis of \(S_i\) and view all these basis vectors as a single vector in \(\bigoplus_i S_i^{\dim_k S_i}\).
If the submodule generated by it were proper, a nonzero simple quotient of the sum would kill that vector.
A nonzero restriction to a summand identifies the quotient with some \(S_i\).
All maps to that quotient from the other simple types vanish, while endomorphisms of \(S_i\) are scalar by taking an eigenvalue over \(k\) and its invariant eigenspace.
This gives an impossible nonzero relation among the chosen basis vectors of \(S_i\).
The kernel \(T\) of this map is nilpotent since it lowers each step of a composition series of the regular module.

If \(v(a)=v(b)\), pad the matrices with zeros to the same size.
Modulo \(T\) the two idempotents are conjugate by equal ranks in each matrix factor.
An invertible matrix modulo \(T\) lifts to a unit since both products with a lifted inverse are the identity modulo a nilpotent ideal.
After conjugation we may therefore assume \(a=b\bmod T\).
Then \(w=ba+(1-b)(1-a)\) is the identity modulo \(T\) and satisfies \(wa=bw\), proving conjugacy.
Thus equal vectors yield isomorphic projectives.

The integer vectors \(v(e_\chi)\) from cyclic groups of order prime to \(p\) already span the full rational vector space on the simple types.
Indeed their reductions in \(k\) are the trace vectors of the corresponding idempotents.
The trace vectors of elements of \(B\) span by the surjectivity just proved and the availability of matrix units.
Write \(x=yu=uy\) in \(\langle x\rangle\), with \(y\) of order prime to \(p\) and \(u\) of \(p\)-power order, by splitting the order into coprime factors.
The operator \(x-y=y(u-1)\) is nilpotent since in characteristic \(p\) a sufficiently high \(p\)-power of \(u-1\) vanishes.
Therefore the trace vectors of \(x\) and \(y\) agree.
Expanding \(y\) in the character idempotents of \(\langle y\rangle\) proves spanning over \(k\).
An integer minor of full rank is then nonzero modulo \(p\), hence nonzero over \(\mathbb Q\).

For a finite \(B\le Q^n\) each cyclic test in \(C\le B\) has the same normalized regular value as in \(C\) itself, since \(B\) is a disjoint union of right cosets of \(C\).
For each \(a\), clear denominators in a rational expression for \(v(a)\) and move negative terms to the other side.
Equality of the resulting direct sum vectors yields isomorphic projectives.
Hence the two additive evaluations, agreeing on all the cyclic tests, agree on every \(a\).
Both preserve direct sums and isomorphisms by applying the ring maps to split matrices.
This proves the assertion for \(Q^n\) and (2) by pullback.
No value on arbitrary nilpotent elements is inferred from this argument.

### Approximate representations of finite index subgroups

First take \(U=G\).
Suppose the approximate assertion fails for some \(u\in H\).
Passing to a subnet, we may assume that \(d^{-1}f_n(S(u)-I_d)\) stays above some \(\epsilon>0\).
For each finite set of pairs in \(G\) and tolerance \(\delta>0\), take one such \(S\) with all their errors below \(\delta/2\).
At this point both \(n\) and \(d\) are fixed.
Lift the matrices involved entrywise to \(A_n\), taking the identity lift at \(1\), and use a single lift \(L_x\) at each group element.
Their product errors \(L_{xy}-L_x L_y\) and the difference \(L_u-I_d\) have exactly the desired \(f_n\) values by descent.

Since the pullback of \(f\) belongs to \(\mathcal K\), use an approximating \(T\) so that \(F^T_n\) gives these finitely many matrices their \(f_n\) values within any prescribed error.
Also make the normalized product errors of \(T^{[n]}\) on \(L_x,L_y\) arbitrarily small, by the finite expansion proved above.
Consequently
\[
                         T'(x)=T^{[n]}(L_x)
\]
of size \(d d_T^n\) over \(A_{n b_T}\), where \(d_T,b_T\) are the parameters of \(T\), has normalized errors below \(\delta\) on the chosen pairs.
Its normalized distance from the identity at \(u\) is at least \(\epsilon/2\).
Take \(T'\) equal to the identity on the unused elements of the group.
Taking a cluster point of the resulting families over increasing finite sets and shrinking tolerances gives a member of \(\mathcal K\) detecting \(u\), a contradiction.
This proves the assertion for \(G\).
It includes ordinary matrices over \(k\), whose ranks are fixed by reduction with invertible matrices over the field.

For general \(U\), the permutation representation of \(G\) on its finite left coset set kills \(H\) by this case, so \(H\subseteq U\).
Choose representatives \(t_i\) with \(t_1=1\).
Induce \(S\) to \(G\) by using in column \(j\) just the block \(S(v)\) at row \(i\) for \(g t_j=t_i v\).
For each fixed pair of group elements the induced product error becomes block diagonal after a row permutation, with blocks the errors at fixed pairs in \(U\), since successive coset decompositions multiply the \(U\)-entries in group multiplication order.
It therefore tends to zero in normalized rank.
At \(u\in H\) the first diagonal block of the difference from the identity is \(S(u)-I_d\).
Extracting this block costs at most the fixed index in normalized rank.
The assertion follows.
For exact representations use constant nets and faithfulness.
Composing \(U\to G\) with \(G\to Q\hookrightarrow(kQ)^\times\) gives the virtual endomorphism assertion.

### A proof using only projective states

For this proof take the projective states \(\rho_n\) of [C650 (3)–(4)](Yin_C_A0650_v1.md#simultaneous-multiplicativity) on \(A_n\) with the same lower bound on \(E\).
Here \(H\) will initially denote a new kernel.
Let \(J\) be the two-sided ideal of \(R\) generated by all entries of all matrix idempotents \(e\) with \(\rho_1(e)=0\).
Every matrix idempotent \(f\) with all entries in \(J\) has value zero.
Indeed the finitely many expressions for its entries can be assembled into
\[
                  f=U\,\operatorname{diag}(e_1,\ldots,e_t)V=UeV
\]
with each \(e_i\) of value zero, using a separate block for each term \(a(e_i)_{uv}b\).
The maps \(eVf\) and \(fUe\) split \(f\) into \(e\), so positivity gives \(\rho_1(f)=0\).
In particular \(J\) is proper.
Set \(H=\{g\in G:g-1\in J\}\), the kernel of \(G\to(R/J)^\times\).
If \(D\subseteq H\) then \(s_{g_i}\) all belong to \(J\), contradicting \(\rho_1(E)\ge1\).
This gives the required nontriviality with \(D\) specified.

For a cyclic subgroup \(C=\langle g\rangle\) of order prime to \(p\), write
\[
          e_\chi=|C|^{-1}\sum_{x\in C}\chi(x)^{-1}x,
       \qquad \mu_C(\chi)=\rho_1(e_\chi)
                      \quad(\chi\in\widehat C=\operatorname{Hom}(C,k^\times)).
\]
These orthogonal idempotents sum to one by finite geometric series.
Thus \(\mu_C\) is a probability distribution.
For \(x\in C\) we have
\[
                   x\in H\quad\Longleftrightarrow\quad
      \chi(x)=1\ \text{for all }\chi\text{ with }\mu_C(\chi)>0.              \tag{5}
\]
Indeed \((x-1)e_\chi=(\chi(x)-1)e_\chi\) puts \(e_\chi\) in \(J\) if \(x\in H\) and \(\chi(x)\ne1\).
In the other direction the expansion of \(x-1\) has only zero-value idempotents when all positive characters are trivial at \(x\).

#### The diagonal maps

Fix \(m\ge1\).
For \(n\ge1\) and each array of \(nm\) independent fair bits \(\varepsilon_{ij}\), use the homomorphism
\[
         G^n\longrightarrow G^{nm},\qquad
                  (x_i)_i\longmapsto(x_i^{\varepsilon_{ij}})_{i,j}.
\]
Applying it to idempotent entries, evaluating by \(\rho_{nm}\) and averaging over the bits gives a state \(\sigma_{n,m}\).
For each \(m\) the resulting family over \(n\) remains consistent, symmetric and multiplicative by (4) and independence of the bits on disjoint blocks.
A common cluster point as \(m\rightarrow\infty\) gives a family of states \(\sigma_n\) with the same properties.

Take a cyclic subgroup \(C=\langle(x_i)_i\rangle\) of \(G^n\) of order prime to \(p\).
For \(C_i=\langle x_i\rangle\) let \(\pi_i:C\to C_i\) be the coordinate projection.
Define \(\nu\) on \(\widehat C\) as the distribution of
\[
              \prod_i(\chi_i\circ\pi_i)^{\varepsilon_i},
\]
with independent \(\chi_i\) of laws \(\mu_{C_i}\) and independent fair bits.
The case \(C_i=1\) gives only the trivial character.
On \(e_\chi\) for \(C\), the state \(\sigma_{n,m}\) takes the value \(\nu^{*m}(\chi)\).
Indeed expand the image of \(e_\chi\) in the external products of the character idempotents for the \(nm\) cyclic coordinate groups.
The scalar coefficient is one exactly when the product of the selected characters restricted to \(C\) is \(\chi\), and zero otherwise by character summation.
Equation (4) then gives the independent probabilities in this expansion.

The support of \(\nu\) contains the identity and generates a subgroup \(L\le\widehat C\) with annihilator \(C\cap H^n\) by (5), since any single coordinate can be selected.
Some convolution power is strictly positive on all of \(L\), by finiteness and padding with copies of the identity.
That power is a mixture with positive weight on the uniform law of \(L\).
Since convolution by any probability on \(L\) preserves the uniform law, taking repeated powers makes the remaining weight tend to zero.
Thus \(\nu^{*m}\) tends to the uniform distribution on \(L\).
For cyclic \(C\), \(L\) consists of all characters trivial on \(C\cap H^n\), as is seen by writing the characters as powers of one generator.
Consequently \(\sigma_n\) has precisely the values in (2) on these idempotents.
In the quotient a character idempotent vanishes unless the character is trivial on the kernel, in which case it becomes a rank one character idempotent of the image.

The preceding proof with the integer vectors \(v(a)\) applies verbatim to two additive evaluations of projectives over \(kB\) for a finite \(B\le G^n\), now comparing \(\sigma_n\) to the normalized regular value on \(\bar B\).
For each cyclic test the latter value can equally be calculated on the image of the cyclic subgroup, by right cosets.
This proves (2) in the projective setting.

#### Further restricting this kernel

For the family \(\rho\) of C650 (4) define \(J_r\triangleleft A_r\) using entries of idempotents of \(\rho_r\)-value zero, as for \(J=J_1\).
The same finite factorization proves that every idempotent over \(J_r\) has value zero and that \(J_r\) is proper.
For every \(r,d\ge1\) and homomorphism \(\psi:G\to\operatorname{GL}_d(A_r)\) use the kernel of its reduction modulo \(J_r\), and put \(H_*\) equal to the intersection of all these kernels.
The natural map \(G\to R^\times\) occurs, so \(H_*\subseteq H\) for the initial kernel in (5).
Thus the nontriviality condition for the specified subgroup remains valid.

For each such \(\psi\), the map \(a\mapsto\rho_r(\psi(a))/d\) on projectives over \(R\) is a state, using the unital linear extension and identifying matrices of blocks with ordinary matrices.
On each finite cyclic \(C\) of order prime to \(p\) its character distribution has common kernel precisely the kernel in \(C\) of \(\psi\) modulo \(J_r\), by the two arguments in (5) with \(\psi(e_\chi)\) and \(\psi(x)-I_d\).
Given a finite list \(\psi_i:G\to\operatorname{GL}_{d_i}(A_{r_i})\), replace each single-coordinate map in the diagonal construction by
\[
           x\longmapsto
           \bigotimes_i \psi_i(x^{\varepsilon_i})
             \in\operatorname{GL}_{\prod_i d_i}(A_{\sum_i r_i}).
\]
Use independent bits for all occurrences and divide each state evaluation by the product of the matrix sizes used in all factors.
These are again unital homomorphisms before evaluation.
For each fixed list and number of repetitions the families obtained by averaging are normalized, symmetric, consistent and multiplicative.
Indeed a unit matrix contributes exactly its size, and external tensor products on disjoint blocks give the product by (4).
For a cyclic test the expansion on independent factors is the same as before, with the individual distributions just described.
In particular the support generates the characters trivial on the intersection of the chosen kernels, since each factor can occur alone.
Taking a cluster point in the number of repetitions and then using the finite group argument gives (2) for the intersection corresponding to this list.

Take a cluster point over all finite lists ordered by inclusion, always including the natural map.
For each finite \(B\le G^n\) the intersection of \(B\) with the powers of the successive kernels eventually equals \(B\cap H_*^n\), since only finitely many element coordinates are involved.
The resulting states consequently give (2) for \(H_*\).
For the following verification let \(\theta:U\to G\) be any homomorphism on a subgroup of finite index.
For the assertion about finite index, take representatives \(t_i\) of the left cosets of \(U\) with \(t_1=1\).
The permutation representation on these cosets is among the tests for \(H_*\), and remains faithful on its finite permutation image after reduction because \(J_1\) is proper.
Hence \(H_*\subseteq U\).
For each \(\psi\) in the definition of \(H_*\), use the block matrix on this coset set whose column \(j\) has only the block \(\psi(\theta(u))\) in row \(i\) when \(g t_j=t_i u\).
Successive decompositions of this equation multiply the \(U\)-entries in the group multiplication order, so this is a homomorphism to a general linear group over \(A_r\).
For \(g\in H_*\) its block at \((1,1)\) must be the identity modulo \(J_r\).
That block equals \(\psi(\theta(g))\), and this holds for every \(\psi\), proving \(\theta(H_*)\subseteq H_*\).

### Scope and comparison

On 15 December 2026 UTC, local searches on the group before the stable letters, Sylvester rank, projective classes and stable finiteness led to [JZ26, Section 3](../audits/literature/JZ26/Yin_U001.md#the-module-surjection-and-the-scalar-counterexample) and [C464](../claims/Yin_C_A0464_v1.md#the-incidence-group-before-the-character-construction).
They supply the split map and the determinant comparison.
The earlier work leaves the implication from stable finiteness to control of the local dimensions open.
The shared public ACME directory and bounded searches on ordered \(K_0\), stable finiteness, tensor powers and group rings gave no direct proof of (2) with the specified subgroup excluded.

For the finite group argument compare the February 2016 author version of Web16, [Theorem 2.1.3, p. 15](../literature/pdf/Web16--author.pdf#page=22), [Theorems 7.3.8–9, pp. 114–115](../literature/pdf/Web16--author.pdf#page=121), [Lemma 9.3.4, p. 146](../literature/pdf/Web16--author.pdf#page=153) and [Theorem 10.2.2, pp. 176–177](../literature/pdf/Web16--author.pdf#page=183).
These passages concern the semisimple structure theorem, projective covers, the decomposition into commuting parts of coprime orders and the Brauer character basis.
The argument above uses integer ranks reduced modulo the prime and does not invoke the Brauer character basis.
These comparisons record the scope inspected, with no priority conclusion.

The [tensor argument in AP17, pp. 16–18](../literature/pdf/AP17.pdf#page=16) concerns injectivity for a group algebra in a rank ultraproduct over a field.
Here the factors are allowed to have abstract Sylvester ranks.
The repeated copies give a common faithful family on the quotient while preserving the approximation condition used in the proof for \(U\).
We do not obtain a field matrix approximation to \(Q\), or a comparison with the regular ranks of arbitrary matrices over \(\mathbb CG\).

## Current assessment

[Selected decision](#decision-reviewed-common-quotient)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:27 |
| status | open |
| reason | The pullback preserves the approximation class, which makes the new quotient itself available for the test on homomorphisms. Both arguments and the simultaneous assertions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All groups and one specified normal subgroup as indicated, simultaneous ranks on the quotient powers, the finite subgroup formula and the approximate assertion. |
| argument | [Argument](#argument) | Selection of the initial rank, closure under tests, tensor separation, convolution, the modular finite group calculation, induction and the projective alternative. |
| dependency | [C650](Yin_C_A0650_v1.md#statement) | Existence of the initial family with the bound for a projective over an ideal, (3)–(4) for the alternative argument and arbitrary product compactness. |
| support | [AP17](../literature/pdf/AP17.pdf#page=16) | Tensor separation in Theorem 7.4 and Claim 7.5, with the correction in (3) of the author manuscript. |
| support | [C473 (5)](Yin_C_A0473_v1.md#separating-one-quotient-value) | Separation of one group value by independent tensor positions. |
| support | [Web16, Theorem 2.1.3](../literature/pdf/Web16--author.pdf#page=22) | Semisimple structure. |
| support | [Web16, Theorems 7.3.8–9](../literature/pdf/Web16--author.pdf#page=121) | Projective covers. |
| support | [Web16, Lemma 9.3.4](../literature/pdf/Web16--author.pdf#page=153) | Splitting into commuting elements of coprime orders. |
| support | [Web16, Theorem 10.2.2](../literature/pdf/Web16--author.pdf#page=183) | Comparison with the basis of Brauer characters. |

### Decision reviewed-common-quotient

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:35 |
| status | proved |
| reason | The independent review confirms the common quotient construction and approximation test in arbitrary cardinality. The projective proof by itself may select a different kernel and does not give faithful ranks on the quotient. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All groups and one specified normal subgroup as indicated, simultaneous ranks on the quotient powers, the finite subgroup formula and the approximate assertion. |
| argument | [Argument](#argument) | Selection of the initial rank, closure under tests, tensor separation, convolution, the modular finite group calculation, induction and the projective alternative. |
| dependency | [C650](Yin_C_A0650_v1.md#statement) | Existence of the initial family with the bound for a projective over an ideal, (3)–(4) for the alternative argument and arbitrary product compactness. |
| support | [AP17](../literature/pdf/AP17.pdf#page=16) | Tensor separation in Theorem 7.4 and Claim 7.5, with the correction in (3) of the author manuscript. |
| support | [C473 (5)](Yin_C_A0473_v1.md#separating-one-quotient-value) | Separation of one group value by independent tensor positions. |
| support | [Web16, Theorem 2.1.3](../literature/pdf/Web16--author.pdf#page=22) | Semisimple structure. |
| support | [Web16, Theorems 7.3.8–9](../literature/pdf/Web16--author.pdf#page=121) | Projective covers. |
| support | [Web16, Lemma 9.3.4](../literature/pdf/Web16--author.pdf#page=153) | Splitting into commuting elements of coprime orders. |
| support | [Web16, Theorem 10.2.2](../literature/pdf/Web16--author.pdf#page=183) | Comparison with the basis of Brauer characters. |
| support | [JZ26, Proposition 2.3](../literature/pdf/JZ26.pdf#page=4) | Descent to the prime field. |
| support | [JZ26, Proposition 2.4](../literature/pdf/JZ26.pdf#page=5) | Faithful ranks imply stable finiteness. |
| support | [AP17 U001](../audits/literature/AP17/Yin_U001.md#ap17-u001) | The index in the displayed third power in Claim 7.5. |
| support | [Web16, Theorem 2.1.1](../literature/pdf/Web16--author.pdf#page=21) | Scalar endomorphisms of simple modules over a splitting field. |
| support | [Web16, Proposition 4.3.1](../literature/pdf/Web16--author.pdf#page=61) | Induction on cosets. |
| support | [Web16, Proposition 6.3.2](../literature/pdf/Web16--author.pdf#page=98) | Annihilator of the simple modules and nilpotence. |
| review | [R602](../audits/reviews/Yin_R_A0602_v1.md#finding) | Independent assessment of the three conclusions, both proofs, the use of C650 with R601 and the stated source attributions. |
