---
author: Yin
---

# Ideals and first modular ranks on local normal series

On 15 December 2026 UTC a delegated researcher for Yin investigated when a first modular rank on one group determines the coefficients needed in [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
The starting results on [a subgroup mapping onto a quotient](../claims/Yin_C_A0684_v1.md#statement), [finite commutators](../claims/Yin_C_A0686_v1.md#statement), [central locally finite subgroups](../claims/Yin_C_A0687_v1.md#statement) and [ascending series](../claims/Yin_C_A0688_v1.md#statement) are fixed separately.
Use their notation for the compatible ranks of [C663](../claims/Yin_C_A0663_v1.md#statement).
For \(k=\mathbb F_p\) write \(f_n\) for the rank at height \(n\) multiplied by \(n\), \(\rho=f_1\) and \(J=\{v\in kU:\rho(v)=0\}\).
The [single subgroup argument of C690](../claims/Yin_C_A0690_v1.md#statement) gives a stronger ideal intersection in its cases.
This draft keeps the product version (18) for comparison on the remaining local series and the three-term obstruction.
The later criteria on these series still require verification.

## Nonzero ideals and products of polynomials on torsion-free nilpotent subgroups

The [iterated wreath product at the end of C688](../claims/Yin_C_A0688_v1.md#an-elementary-amenable-group-where-the-induction-cannot-start) does not admit the normal series used there.
Nevertheless it satisfies a stronger coefficient assertion.
The order of the finite tests matters here.
In the directed union inside that group we can add one new layer **after** seeing the finite support, and use only its torsion-free lamps.
The resulting control on the directed union can be used again for the automorphism shifting the layers.

### An ideal criterion and its scope

For a fixed field \(k\) and a group \(V\), let \(\mathcal M_k(V)\) consist of all finite products of nonzero polynomials in \(kB\) for finitely generated torsion-free nilpotent subgroups \(B\le V\), varying with the factors.
Include the identity.
We study the condition
\[
  \begin{split}
   &\text{for every finite-index }V_0\le V,\text{ every nonzero
               two-sided ideal of } kV_0\\
   &\hspace{42mm}\text{meets }\mathcal M_k(V_0).                       \tag{18}
  \end{split}
\]
Every factor is regular on its own group by [C583](../claims/Yin_C_A0583_v1.md#division-rings-and-coefficient-maps) over a prime field, or by [Kropholler, Linnell and Moody, Theorem 1.4](../literature/pdf/KLM88.pdf#page=2) over any field.
Regularity means being a non-zero-divisor on both sides.
It passes to the overgroup by left and right cosets, so these products are regular.

The following assertions hold.

* For \(k=\mathbb F_p\) and \(D(U)\), every first rank of [C663](../claims/Yin_C_A0663_v1.md#statement) on \(kU\) is faithful on nonzero polynomials on every subgroup \(V\le U\) satisfying (18).
  In particular \(D(G)\) implies \(\mathrm{EF}_p(G)\) if the intersection \(S\) of kernels of maps from \(G\) to sofic groups satisfies (18) for \(k=\mathbb F_p\).
* Condition (18) is preserved under directed unions.
  It passes from a normal amenable subgroup \(K\triangleleft V\) to \(V\) when the quotient is finite or abelian and \(V\) has no nontrivial finite normal subgroup.
  It also holds if every finite subset lies in a subgroup with the separating action described below.
* Every group with **no nontrivial normal locally finite subgroup** and a continuous increasing normal series of locally nilpotent or locally finite factors as in [C688](../claims/Yin_C_A0688_v1.md#statement) satisfies (18).
  The condition holds in particular for every torsion-free elementary amenable group and for the finitely generated example \(\Gamma\) in C688.
  For both these latter assertions the arguments work over every field.
* If \(V\) has any nontrivial normal locally finite subgroup, (18) fails.
  This is a restriction on the ideal criterion itself, even when stable finiteness follows by another method.

Here \(D\) and \(\mathrm{EF}_p\) have the [conventions of A0008](../tasks/Yin_T_A0008_v2.md#original-question), including the omitted-zero determinant with the regular trace summed on matrix diagonals.

### First ranks and evaluations

For the first assertion take the ideal of polynomials of first rank zero, restricted to \(kV\).
Every factor in \(\mathcal M_k(V)\) has rank one by [C683](../claims/Yin_C_A0683_v1.md#statement).
Every product then has rank one by the [Sylvester lower bound](../claims/Yin_C_A0673_v1.md#elementary-matrix-comparisons).
Thus (18) makes the ideal zero.

For \(U=S\) use the compatible ranks factoring at \(p\) through the larger ring of [C604](../claims/Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups), as constructed in [C680](../claims/Yin_C_A0680_v1.md#ranks-on-the-larger-ring).
For any \(x\) in the evaluation kernel, the reductions of \((t^{-1}x)|_S\) modulo \(p\) have rank zero for every \(t\in G\) by C604 (1).
Thus \(x\equiv0\bmod p\) on the whole group.
The [division argument of C587](../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) puts \(x/p\) in the same rational evaluation ring and in the same kernel.
Iteration gives \(x=0\).
The remaining direction and invertibility of pivots are in [C587](../claims/Yin_C_A0587_v1.md#two-evaluations-of-an-inverse).

### Isolating a support on a normal subgroup

We use a single operation.
Let \(K\triangleleft V\) be amenable and satisfy (18), put \(C=C_V^{\rm f}(K)\) in the [notation of C684](../claims/Yin_C_A0684_v1.md#statement), and suppose \(a\in kV\) belongs to a two-sided ideal \(I\).
Then
\[
           w(a|_C)\in I
                 \quad\text{for some }w\in\mathcal M_k(K).             \tag{19}
\]
Indeed [C646 (5)](../claims/Yin_C_A0646_v1.md#exact-isolation-using-følner-sets) gives this first with a nonzero polynomial \(v\in kK_0\) for a finite-index subgroup \(K_0\le K\) centralizing the support of \(a|_C\).
To use the formula over any field, take the columns on the group labels in the proof of C646 directly over \(k\).
The marking argument uses just the value one in each occupied coordinate and the description of orthogonal vectors by the marked positions.
It gives column rank exceeding the number of coordinates in all parts except the first.
A linear combination over \(k\) therefore gives zero in all those other parts and a nonzero first part, and acts by the same coefficient identity on the original labels with arbitrary \(k\)-coefficients.
Now the ideal \(kK_0 v kK_0\) contains some \(w\in\mathcal M_k(K_0)\) by (18).
The right multipliers in this expression commute with \(a|_C\), proving (19).

The local separating action sufficient for (18) is the following.
For each finite set \(F\subseteq V\) containing the identity there is a subgroup \(H\) containing it and an amenable subgroup \(K\triangleleft H\) satisfying (18), such that
\[
                         F\cap C_H^{\rm f}(K)=\{1\}.                   \tag{20a}
\]
Indeed given a nonzero ideal in \(kV_0\) with \(V_0\le V\) of finite index, left translate a polynomial in it to have nonzero identity coefficient and take its support for \(F\).
Use \(H\cap V_0\) and \(K\cap V_0\).
The latter satisfies (18) by finite index and the finite-orbit test on each element of \(H\cap V_0\) is unchanged by replacing \(K\) by a finite-index subgroup.
Apply (19) to the intersection ideal in \(k[H\cap V_0]\).
The restriction is a nonzero scalar, so rescaling proves (18).
More generally (18) passes to any group in which every finite subset is contained in a subgroup satisfying (18), by using this intersection of ideals directly.
This proves closure under directed unions.

For the obstruction, suppose \(D\triangleleft V\) is nontrivial and locally finite.
Every torsion-free nilpotent subgroup embeds in \(V/D\).
The image of every factor in \(\mathcal M_k(V)\) is therefore still regular by coset decomposition on the quotient.
The nonzero ideal \(\ker(kV\to k[V/D])\) misses \(\mathcal M_k(V)\), proving failure of (18).

### Extensions and normal series

Let \(K\triangleleft V\) be amenable and satisfy (18), with \(V/K\) finite or abelian and with no nontrivial finite normal subgroup of \(V\).
Take any finite-index \(V_0\le V\) and put \(K_0=K\cap V_0\).
The group \(V_0\) has no nonidentity torsion element of finite conjugacy class.
Indeed it would also have finite conjugacy class in \(V\), and its normal closure would be finite by the [finite conjugacy calculation of C412](../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection).
The group \(K_0\) satisfies (18), so has no nontrivial normal locally finite subgroup by the obstruction just proved.

Put \(C=C_{V_0}^{\rm f}(K_0)\) and \(\Delta=C\cap K_0\).
This is the subgroup of \(K_0\) of elements with finite conjugacy class in \(K_0\).
It is torsion-free abelian by the same finite conjugacy calculation and the absence of normal locally finite subgroups of \(K_0\).
It is central in \(C\), since conjugation preserves \(\Delta\) and each \(c\in C\) fixes some positive power of each element of \(\Delta\).
We check that \(C\) is torsion-free nilpotent of class at most two.

If \(V_0/K_0\) is finite, then \(C/\Delta\) is finite, so every element of \(C\) has finite conjugacy class in \(C\).
The torsion subgroup is locally finite, characteristic in \(C\) and maps injectively to this finite quotient.
It is therefore finite and normal in \(V_0\), hence trivial.
The central subgroup of finite index then makes \(C\) abelian by C412.
If \(V_0/K_0\) is abelian, the commutators of \(C\) lie in its central subgroup \(\Delta\).
A torsion element has trivial commutators by the commutator power identity and torsion-freeness of \(\Delta\).
The torsion elements now form a central subgroup of \(C\) mapping injectively into the abelian quotient \(V_0/K_0\).
This subgroup is normal in \(V_0\), and the injective projection makes conjugation by \(V_0\) trivial on it.
Thus every element there is a torsion element with finite conjugacy class in \(V_0\), hence trivial.

For a nonzero ideal in \(kV_0\) left translate a nonzero element \(a\) to have a nonzero identity coefficient.
By (19) the ideal contains \(w(a|_C)\) with \(w\in\mathcal M_k(K_0)\).
The last factor is nonzero and belongs to the group algebra of a finitely generated torsion-free nilpotent group by the preceding calculation.
This proves (18) under the extension hypotheses.
The [hierarchy of C646](../claims/Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier) now gives (18) on torsion-free elementary amenable groups by starting at the trivial group, since each subgroup encountered is again torsion-free.

For the asserted normal series assume \(V\) has no nontrivial normal locally finite subgroup.
The same is true of a finite-index \(V_0\).
In fact if a locally finite subgroup is normal in \(V_0\), intersect it with the normal core of \(V_0\) in \(V\).
The intersection is normal in the core and its finitely many \(V\)-conjugates are all normal there.
Their product is locally finite by extension and normal in \(V\), hence trivial.
The original subgroup is then finite and normal in \(V_0\), and each of its elements has finite conjugacy class in \(V\), forcing triviality as before.

Fix a nonzero ideal \(I\subseteq kV_0\).
Suppose it misses \(\Sigma=\mathcal M_k(V_0)\).
Run the [induction of C688](../claims/Yin_C_A0688_v1.md#induction-along-the-normal-series) on the series intersected with \(V_0\), retaining the condition \(I_H\cap\Sigma=\varnothing\) in place of its finite idempotent exclusion.
Every normal locally finite subgroup formed there, including the torsion subgroup at a successor, is trivial since it is normal in \(V_0\).
Thus the three restrictions on torsion are unnecessary.
For [C688 (2)–(3)](../claims/Yin_C_A0688_v1.md#restriction-detected-in-finitely-generated-groups), take \(D=1\) and the trivial torsion subgroup.
The multiplier there is a nonzero polynomial on a finitely generated torsion-free nilpotent subgroup, hence lies in \(\Sigma\).
The construction over \(k\) uses the same columns as in (19).
If the new restriction belonged to \(\Sigma\), its product with that multiplier would contradict the preceding condition.
At limits use finite support as in C688.

The last subgroup \(H\) is torsion-free abelian by that induction.
Every nonzero restriction to it belongs to \(\Sigma\), so every restriction must vanish.
This is impossible by translating a nonzero coefficient to the identity.
We have proved (18) for the asserted series without any restriction on its ordinal length.

### The two-sided sequence of wreath products

Use the [groups \(W_{i,j},W,\Gamma\) of C688](../claims/Yin_C_A0688_v1.md#an-elementary-amenable-group-where-the-induction-cannot-start).
For a finite subset of \(W\) in \(W_{i,j}\), take \(H=W_{i-1,j}\) in (20a).
Take \(K\) to be just the infinite cyclic coordinates of the new lamps, the direct sum of copies of \(\mathbb Z\) indexed by \(W_{i,j}\).
This is a torsion-free abelian normal subgroup and satisfies (18).
Each nonidentity \(g\in W_{i,j}\) moves the lamp at the identity to a different position.
The differences for positive powers of that lamp are all distinct, so \(g\notin C_H^{\rm f}(K)\).
Thus (20a) holds and \(W\) satisfies (18).

The group \(W\) is amenable by [C646](../claims/Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier), and normal in \(\Gamma\) with infinite cyclic quotient.
The [normal subgroup argument in C688](../claims/Yin_C_A0688_v1.md#an-elementary-amenable-group-where-the-induction-cannot-start) excludes every nontrivial finite normal subgroup of \(\Gamma\).
Hence \(\Gamma\) satisfies (18) by the extension calculation.
In particular if \(D(G)\) and \(S\) is isomorphic to \(\Gamma\), then \(\mathrm{EF}_p(G)\) holds at every prime.
There is no assertion that this isomorphism occurs for a given group.

The genuine issue at a directed union is that earlier subgroups may have nontrivial normal locally finite subgroups even if the whole group has none.
Condition (18) fails on each such earlier subgroup.
In the example the choice of a new subgroup containing the particular finite test resolves that issue by (20a).
The calculation gives no such choice for arbitrary elementary amenable groups.


## A three-term obstruction to lifting the ideal argument and a rank test by powers

The ideal criterion (18) fails when there is a normal locally finite subgroup.
One might try to require it just of principal ideals whose generator has support mapping injectively modulo the largest such subgroup.
Here is a counterexample even when the quotient is free abelian of rank two.
We also give a consequence of the [two-height comparison of C673](../claims/Yin_C_A0673_v1.md#statement) for that same difficulty.
It applies directly to the kernel of the first rank, without assuming that a chosen nonzero residue lifts to one family vanishing at all heights.

### The group and the polynomial

Fix a prime \(p\), \(k=\mathbb F_p\), \(\Lambda=k[X^{\pm1},Y^{\pm1}]\) and its fraction field \(D=k(X,Y)\).
Use pairs \((a,g)\) with \(a\in D,\ g\in\langle X,Y\rangle\le D^\times\), multiplying by
\[
                            (a,g)(b,h)=(a+g b,g h).
\]
Put
\[
              x=(0,X),\qquad y=((X-1)^{-1},Y),\qquad L=\langle x,y\rangle .
\]
Then \(x y x^{-1}y^{-1}=(1,1)\) in pair notation, the translation by one.
Its conjugates and sums generate all translations by \(\Lambda\).
These form a normal subgroup \(A\) and \(L/A\simeq\mathbb Z^2\), since the quotient generators commute and their multiplier coordinates generate freely as an abelian group.
The additive group \(A\) is locally finite elementary abelian of exponent \(p\).
Every locally finite subgroup of \(L\) maps trivially to the torsion-free quotient, so \(A\) is the largest one.

No abelian subgroup of \(L\) projects to a subgroup of rank two.
Otherwise there would be commuting elements with multiplier coordinates \(X^m,Y^n\) for some \(m,n\ge1\), since a rank two subgroup has finite index in \(\mathbb Z^2\).
They must have the form
\[
           (f,X^m),\qquad \left(g+\frac{1+Y+\cdots+Y^{n-1}}{X-1},Y^n\right)
                                \qquad(f,g\in\Lambda)
\]
by comparison with \(x^m,y^n\).
The commutation equation would give
\[
              (1+X+\cdots+X^{m-1})(1+Y+\cdots+Y^{n-1})
                            \in (X^m-1,Y^n-1)\Lambda .
\]
In the quotient \(k[C_m\times C_n]\) the left side is the sum of all the distinct group labels, which is nonzero even when \(p\) divides \(mn\).

Every torsion-free subgroup embeds in the abelian quotient, so is abelian and has image of rank at most one.
In particular \(L\) also has no subgroup of bounded finite subgroup orders mapping onto \(\mathbb Z^2\).
Indeed the intersection of such a subgroup with \(A\) would be finite.
No finite nontrivial subgroup of \(A\) is normalized by an element projecting to \(X\), since distinct powers of \(X\) take each nonzero element of \(\Lambda\) to distinct elements.
The intersection would therefore be trivial, contradicting the rank two calculation.

Consider \(v=1+x+y\in kL\).
Its three labels project injectively, and its image in \(k[L/A]\) is nonzero.
Yet \(kL v kL\) misses \(\mathcal M_k(L)\) of (18).
Indeed the group-algebra homomorphism
\[
                   kL\longrightarrow k[L/A]\longrightarrow k(t),
                              \qquad X\mapsto t,\quad Y\mapsto-1-t
\]
kills \(v\).
On every infinite cyclic subgroup of \(L\), the generator maps to \(t^a(-1-t)^b\) for some \((a,b)\ne(0,0)\), a nonconstant rational function by its orders at \(0,-1\).
It is transcendental over \(k\), for its nonzero powers are distinct whereas every nonzero element of a finite extension of \(k\) has finite order.
The homomorphism is therefore injective on the group algebra of each torsion-free subgroup, including the trivial one.
All products in \(\mathcal M_k(L)\) have nonzero image in this field.
This is the asserted obstruction at the level of ordinary ideals.

### An assertion for the first rank

Let \(D(U)\) hold for a group \(U\), let \(f_n\) be \(n\) times the rank at height \(n\) for any compatible family as in [C663](../claims/Yin_C_A0663_v1.md#statement), needing just the bound at \(p\), and put \(\rho=f_1\) on \(kU\).
Now let \(L\le U\) be any subgroup with locally finite abelian normal subgroup \(A\) and torsion-free locally nilpotent quotient \(Q\).
Let \(\pi:L\to Q\) also denote the induced projection on group rings.
Then
\[
                          v\in kL,\quad \rho(v)=0
                      \quad\Longrightarrow\quad \pi(v)=0 .           \tag{20}
\]
In particular the three-term element above cannot lie in such a rank kernel.
If \(A\) is a \(p\)-group, no finite square matrix over that kernel on \(kL\) fixes a nonzero column, by applying [C591 v2](../claims/Yin_C_A0591_v2.md#injectivity-over-a-locally-p-indicable-subgroup) to the difference from the identity.
This conclusion is local on \(L\) since only the supports of the matrix and column are needed.
It can thus be used in the [coset argument of C683](../claims/Yin_C_A0683_v1.md#the-fixed-column-over-the-sofic-radical) for stable finiteness at \(p\) when the sofic radical is locally contained in subgroups of this form with \(p\)-group kernel.

### Exact selection with a logarithmic cost in each of two steps

For \(s\ge1\) nontrivial characters \(\eta_1,\ldots,\eta_s\) of a finite abelian group \(T\) into the roots of unity, we need a linear combination of evaluations
\[
                       P(\psi)=\sum_{t\in T} a_t\psi(t)
\]
with \(P(1)=1,\ P(\eta_i)=0\) for every \(i\), and \(v_p(a_t)\ge-d\) for some integer
\[
                               d=O_p\big(\log^2(2+s)\big).             \tag{21}
\]
The coefficient rings \(O\), roots and normalization \(v_p(p)=1\) are those of [C686](../claims/Yin_C_A0686_v1.md#finite-coefficients-and-a-test-at-a-prescribed-precision).
Choose \(r=\lceil\log_2(2s)\rceil\) elements of \(T\) such that each listed character is nontrivial on some chosen element.
Indeed for independent uniform elements the failure probability is at most \(s\,2^{-r}<1\).

For each chosen element collect the distinct nonidentity values \(\xi\) there of the listed characters.
Use the polynomial in one variable
\[
                      \prod_\xi\frac{Z-\xi}{1-\xi}.
\]
It equals one at the identity and vanishes at those values.
A denominator costs zero when the value has nontrivial prime-to-\(p\) part, since that part reduces to a nonidentity residue.
At order \(p^j\), \(j\ge1\), there are at most \(\min(s,(p-1)p^{j-1})\) distinct values and each denominator costs \(1/((p-1)p^{j-1})\) by [C597](../claims/Yin_C_A0597_v1.md#valuations-and-distributed-zeros).
The sum of these costs is \(O_p(\log(2+s))\), splitting at \(1+\lceil\log_p s\rceil\) and summing a geometric tail.
Multiply the \(r\) polynomials evaluated at the corresponding \(\psi(t)\).
Their monomials are evaluations on \(T\), proving (21).
For an empty list take the constant function one with \(d=0\).

### The power comparison

Suppose \(\rho(v)=0\) and \(\pi(v)\ne0\).
Take an integral lift \(a\) of \(v\).
For \(m\ge1\), [C673 (1)](../claims/Yin_C_A0673_v1.md#statement) gives \(f_m(a^m)\le m f_1(a)=0\).
Since \(kQ\) is a domain by [C583](../claims/Yin_C_A0583_v1.md#chains-for-nilpotent-groups) on finitely generated subgroups, \(\pi(v)^m\ne0\).
Choose \(t\in L\) so \(b=a^m t^{-1}\) has projected identity coefficient nonzero modulo \(p\).
Thus \(f_m(b)=0\).

The number of degrees in \(Q\) of the support of \(b\) is bounded by a fixed polynomial in \(m\).
Here is a direct count in the nilpotent subgroup of \(Q\) generated by the projected support of \(a\).
Start with a fixed symmetric generating set of weight one.
When exchanging two letters \(u,v\) in a word insert the commutator \(u^{-1}v^{-1}u v\) after \(v u\), with weight one above the maximum of their weights.
By the definition of the lower central series a weight \(j\) letter belongs to its \(j\)-th term.
Thus there are only finitely many possible letters up to the nilpotency class, and greater weights can be discarded.
Sort by adjacent exchanges of inversions in a fixed order on these finitely many letters.
Each pair of occurrences crosses at most once.
The number of letters of each next weight is therefore bounded by the square of the total number at lower weights, starting with \(m\) occurrences.
Induction bounds all occurrences by a polynomial and ensures termination of the exchanges.
The finitely many counts in sorted words then give a polynomial bound on distinct products.
Right translation does not change it.

Put \(C=C_L^{\rm f}(A)\), and let \(H\le C\) be generated by the support of \(b|_C\).
As in [C686](../claims/Yin_C_A0686_v1.md#a-character-of-the-kernel-in-a-finitely-generated-subgroup), \(H\) acts with finite image on \(A\).
Its image in \(Q\) is finitely generated nilpotent, hence finitely presented by [C688](../claims/Yin_C_A0688_v1.md#what-the-initial-restriction-must-preserve).
It follows by that same finite relator argument that \(F=H\cap A\) is finite.
For \(N_F=\sum_{f\in F} f\) choose a polynomial \(u\in\mathbb ZH\) supported on one representative for each occupied \(F\)-coset of \(b|_C\), with the corresponding coefficient sum.
Then
\[
                          N_F (b|_C)=N_F u,\qquad \rho(\bar u)=1 .
\]
Indeed the projected identity coefficient survives since \(A\le C\).
The reduction \(\bar u\) is regular by the [two-sided order and maximal coset argument of C688](../claims/Yin_C_A0688_v1.md#restriction-detected-in-finitely-generated-groups), and \(H\) has bounded finite subgroup orders and is elementary amenable, so [C683](../claims/Yin_C_A0683_v1.md#statement) applies.

Repeat the [finite character choice of C686 (4)](../claims/Yin_C_A0686_v1.md#pulling-the-test-back-from-a-subgroup) on the support of \(b\), taking \(Y=N_F\) there.
For the conjugation actions on \(A\) we need just one label per occupied degree in \(Q\), since the subgroup \(A\) is abelian.
We obtain a finite \(T\le A\), a finite group \(F_1\le A\) containing it and its indicated conjugates, and a character \(\chi\) of \(F_1\) with
\[
       X=\sum_{f\in F_1}\chi(f)^{-1}f,\qquad N_F X\ne0,\qquad
       \eta_g(t)=\chi(g t g^{-1}t^{-1})\quad(t\in T).
\]
The character \(\eta_g\) is trivial for the retained labels in \(C\) and nontrivial for all others.
For the latter list use the exact selection (21), with \(s\) at most the polynomial bound above.
Then \(d=O_p(\log^2(2+m))\) with constants also depending on \(v\) and its lift, so for large \(m\) we have \(d<m\).
Writing \(Z=p^d\sum_{t\in T} a_t\chi(t)^{-1}t\) over \(O\), the computation of [C686 (5)](../claims/Yin_C_A0686_v1.md#pulling-the-test-back-from-a-subgroup) gives the exact equality
\[
                        (N_F X)b Z = p^d (N_F X) u .                  \tag{22}
\]
In this calculation \(N_F\) and \(X\) commute, and \(X g t=\chi(g t g^{-1})Xg\) for each listed label.

Expand coefficients of \(O\) by multiplication matrices over \(\mathbb Z_p\) as in C686 and set \(Y=N_F X\).
Right multiplication by \(u\) preserves the ranks at every height by [C680 (3)](../claims/Yin_C_A0680_v1.md#ranks-on-the-larger-ring).
Using (22), \(f_m(b)=0\) and the two-height inequality gives
\[
            f_{m-d}(Y)=0,\qquad
            f_{n+m-d}(Y)=f_{n+m}(Y b Z)\le f_n(Y)\qquad(n\ge1).
\]
Since \(m-d>0\), monotonicity and iteration give rank zero at every height.
This contradicts \(Y\ne0\) on its fixed finite support by the [finite support bound of C680 (4)](../claims/Yin_C_A0680_v1.md#ranks-on-the-larger-ring), after dividing a nonzero entry by its common power of \(p\).
The support can depend on \(m\), since \(m\) was fixed before allowing \(n\) to vary.
This proves (20).

This calculation controls the projection of the first rank kernel.
It does not assert full rank for every polynomial with nonzero projection.
The number of distinct actions of labels on \(A\), as opposed to all the labels inside \(A\), is what gives the sublinear cost in (22).
For exponential growth of the set of projected products the bound in (21) alone does not give \(d<m\).


## Passing from nilpotent supports to an entire quotient in the first rank test

Here is a strengthening of the power comparison.
The support to be counted in (21) can be taken **after** collecting the coefficients under projection away from the locally finite kernel.
A second finite group sum removes the difference between two lifts of a power.
The order of this finite group does not enter the character cost.

### Projection of the rank kernel

For a fixed field \(k\) consider the following condition on a group \(Q\).
Every nonzero two-sided ideal of \(kQ\) contains a nonzero polynomial supported in a finitely generated torsion-free nilpotent subgroup of \(Q\).
We will also use the version requiring this assertion in every finite-index subgroup of \(Q\).

For \(k=\mathbb F_p\) suppose \(D(U)\) and take any first rank \(\rho\) as in [C663](../claims/Yin_C_A0663_v1.md#statement).
Let \(L\le U\) have a locally finite abelian normal subgroup \(A\), and write \(\pi:L\to Q=L/A\).
If \(Q\) satisfies the indicated ideal condition, even just on \(Q\) itself, then
\[
                          \pi(\ker\rho\cap kL)=0.                      \tag{23}
\]
Here \(\ker\rho\) is the ideal of polynomials of first rank zero.
There is no requirement on the action on \(A\) or any lift of a subgroup of \(Q\).

The ideal condition including finite-index subgroups holds for the groups proved to satisfy (18) by the constructions above.
More explicitly, it holds for torsion-free elementary amenable groups, for groups with the normal series of [C688](../claims/Yin_C_A0688_v1.md#statement) and no nontrivial normal locally finite subgroup, and for [the group \(\Gamma\) there](../claims/Yin_C_A0688_v1.md#an-elementary-amenable-group-where-the-induction-cannot-start).
It passes through the local construction (20a) of the separating action argument and through the finite or abelian extensions in the proof of (18), when the corresponding stronger condition is used on the input groups.
We do not infer this stronger condition from the abstract statement (18) for arbitrary groups.

### Keeping the supports in one nilpotent subgroup

The local separating action proof works as written if (19) is required to produce a nonzero \(w\) supported on **one** finitely generated torsion-free nilpotent subgroup of the chosen finite-index centralizer.
Indeed \(w\) is chosen in the ideal \(kK_0 v kK_0\) and the desired property is available there by the stronger finite-index hypothesis.

In the finite or abelian extension proof the resulting \(w\) belongs to such a subgroup \(B_1\le K_0\) centralizing the support of \(a|_C\).
The latter generates a finitely generated torsion-free nilpotent subgroup \(B_2\).
Consequently the ideal contains \(w(a|_C)\), a regular polynomial on \(B=B_1 B_2\).
Indeed its two factors are regular by their domain property and coset decomposition, and \(B\) is finitely generated nilpotent since the two subgroups commute.
This reasoning also works for the normal series argument.
There one can start with an ideal missing every regular polynomial on a finitely generated nilpotent subgroup.
When a new coefficient restriction has a nonzero such polynomial \(b\), choose the multiplier in [C688 (3)](../claims/Yin_C_A0688_v1.md#restriction-detected-in-finitely-generated-groups) for a preimage \(a\) with that restriction.
The torsion subgroup in that construction is trivial by the ambient hypothesis.
Thus the multiplier is regular and its subgroup centralizes \(\operatorname{supp} b\), by the choice of \(L_0\) there.
The resulting nonzero product is supported on another finitely generated nilpotent subgroup, a contradiction at the preceding step.
The multiplier and the regular restricted polynomial have regular product by the same coset decomposition.
The terminal subgroup is torsion-free abelian, so every nonzero restriction there is regular.
At limits the polynomial and its subgroup are unchanged.

To return from a regular polynomial \(u\) on a finitely generated nilpotent \(B\) to a torsion-free support, choose a torsion-free subgroup \(B_0\) of finite index by [C583](../claims/Yin_C_A0583_v1.md#chains-for-nilpotent-groups) and pass to its normal core.
The group \(B\) is elementary amenable with bounded finite subgroup orders by [C688](../claims/Yin_C_A0688_v1.md#two-group-calculations).
In the [finite extension of Artinian fractions in C683](../claims/Yin_C_A0683_v1.md#localizing-a-normal-subgroup), \(u^{-1}\) exists and admits a common regular right denominator \(s\in kB_0\), with \(u^{-1}s\in kB\).
Then \(s=u(u^{-1}s)\) belongs to the ideal in question.
The nilpotent subgroup \(B_0\) is finitely generated, giving the desired support.
The same reasoning applies to a field \(k\) other than a prime field since the fraction existence used there is [Kropholler, Linnell and Moody, Theorem 1.2](../literature/pdf/KLM88.pdf#page=2) over a field.

The directed union step for the stronger condition just intersects the ideal with the subgroup algebra containing a chosen nonzero element.
Thus the extension and local arguments cover all the classes indicated above.
In the extension step for torsion-free ambient groups \(B\) is already torsion-free, although this need not follow from the two individual subgroups being torsion-free.

### Removing the extra labels of a lift

Suppose the left hand side in (23) is nonzero.
It is an ideal by surjectivity.
Choose \(v\in\ker\rho\cap kL\) such that \(0\ne\pi(v)\) is supported on the indicated subgroup \(B\le Q\).
Lift \(v\) integrally to \(a\in\mathbb Z L\) using coefficients on the original labels.
We can arrange that \(\pi(a)\) is supported just on \(\operatorname{supp}\pi(v)\) by subtracting multiples of \(p\) on individual labels of the other occupied cosets.
Choose \(a'\) by placing each collected coefficient of \(\pi(a)\) at a single representative of its degree.
In general \(a'\) need not have zero first rank.

For \(m\ge1\) choose a translate \(t\) projecting into \(B\) so that
\[
                 b=a^m t^{-1},\qquad b'=(a')^m t^{-1}
\]
have the same projected polynomial with identity coefficient nonzero modulo \(p\), using the domain \(kB\).
There is a finite \(F_0\le A\) with
\[
                         N_{F_0}(b-b')=0,\qquad
                         N_{F_0}=\sum_{f\in F_0}f.
\]
Indeed the difference has projected coefficients zero exactly over the integers.
Write it as a finite sum of scalar multiples of \((f-1)g\) with \(f\in A\), and take the subgroup generated by these \(f\)'s.
The same identity holds for any larger finite subgroup of \(A\).

Use \(C=C_L^{\rm f}(A)\) and \(H\) generated by \(\operatorname{supp}(b'|_C)\).
The proof of (20) in the power comparison gives a finite \(F=H\cap A\) and a polynomial \(u\in\mathbb ZH\) with \(N_F(b'|_C)=N_F u,\ \rho(\bar u)=1\).
Indeed all projected labels of \(b'\) lie in \(B\), so the image of \(H\) is still finitely generated torsion-free nilpotent.
The number of projected labels of \(b'\) is bounded by the fixed polynomial count on powers in \(B\).
Neither fact is required of the uncollected lift \(b\).

Take \(F_2=\langle F_0,F\rangle\le A\).
Apply the [finite character choice of C686 (4)](../claims/Yin_C_A0686_v1.md#pulling-the-test-back-from-a-subgroup) to \(b'\), with \(Y=N_{F_2}\) in that calculation.
It gives \(X\) with \(N_{F_2}X\ne0\).
The order of \(F_2\) can enlarge the auxiliary subgroup on which characters are chosen, but the cost (21) depends only on the number of projected labels of \(b'\).
Thus with the same \(Z,d\) constructed from these labels in the power proof,
\[
                    (N_{F_2}X)b Z=(N_{F_2}X)b' Z
                                       =p^d (N_{F_2}X)u .
\]
The first identity uses the commutativity of \(kA\) and its integral coefficient extensions.
For the second, \(N_{F_2}\) is a left multiple of \(N_F\), and \(d<m\) for large \(m\).
We have \(f_m(b)=0\), which is the only rank hypothesis on the powered lift needed on the left.
The same comparison as in (22) forces the nonzero \(N_{F_2}X\) to have rank zero at every height, a contradiction.
This proves (23).

### A consequence for directed unions

Let \(V\le U\) be a directed union of groups \(L_i\) with locally finite abelian normal subgroups \(A_i\) such that \(L_i/A_i\) satisfies the ideal condition used in (23).
For every \(v\in\ker\rho\cap kV\), its image modulo the largest normal locally finite subgroup \(R\) of \(V\) vanishes.
To prove this choose, for each difference \(g h^{-1}\notin R\) of labels of \(v\), a finite list of conjugates of that difference generating an infinite subgroup.
Such a list exists since otherwise its normal closure would be locally finite.
One \(L_i\) contains all labels and all these conjugating elements.
Then no indicated difference belongs to \(A_i\), by normality there and local finiteness.
The partition of the support by \(A_i\)-cosets refines the partition by \(R\)-cosets.
All sums on the first partition vanish by (23), so all sums on the second vanish.

In particular the first rank is faithful on nonzero polynomials of \(V\) when \(V\) has no nontrivial normal locally finite subgroup.
For \(V=S\) in the one-group setting this gives \(\mathrm{EF}_p(G)\) by the same [division argument of C587](../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) used for (18), choosing the [larger ring ranks of C680](../claims/Yin_C_A0680_v1.md#ranks-on-the-larger-ring).
No hypothesis that \(A_i\) remains normal in the directed union was imposed.


## A local series criterion from the first rank

Only the first rank kernel, with no choice of lifts vanishing at all heights, is needed for the following variant of [C688](../claims/Yin_C_A0688_v1.md#statement).
It is therefore possible to use the series on subgroups chosen after the supports of a matrix and column are known.
These subgroups need not themselves be normal.
We replace the full multiplicative set in that argument by prescribed products with commuting supports.

### A condition with two commuting groups

Let \(D(U)\) hold, \(k=\mathbb F_p\), and \(\rho=f_1\) for any compatible family as in [C663](../claims/Yin_C_A0663_v1.md#statement), needing just the bound for this prime.
Write \(J=\ker\rho\subseteq kU\).
Take \(L\le U\) with a locally finite abelian normal \(p\)-subgroup \(A\), and put \(V=L/A\), with projection \(\pi\).
Suppose \(V\) has no nontrivial normal locally finite \(p\)-subgroup and has a continuous increasing series by \(V\)-normal subgroups with locally nilpotent or locally finite successive factors.
Then no finite square matrix over \(J\cap kL\) fixes a nonzero column over \(kL\).

Consequently under \(D(G)\), stable finiteness over every field of characteristic \(p\) follows if every finite subset of the sofic radical \(S\) is contained in some such \(L\le S\).
For this consequence apply the [coset argument of C683](../claims/Yin_C_A0683_v1.md#the-fixed-column-over-the-sofic-radical) on \(U=S\).
A putative fixed column over \(kS\) and its finite matrix have all their supports in one such subgroup.
In particular the normal abelian subgroup \(A\) and the series of \(L/A\) are permitted to vary with the finite set.

Without imposing any assumptions on \(V\), we will show that the two-sided ideal \(I=\pi(J\cap kL)\) in \(kV\) satisfies
\[
       e s\notin I\quad
        \left(
          \begin{array}{l}
           D,B\le V,\quad D\ \text{finite},\quad [D,B]=1,\\
           B\ \text{finitely generated with finite normal subgroup
                           and nilpotent quotient},\\
           0\ne e=e^2\in kD,\qquad s\ \text{regular in }kB
          \end{array}
        \right).                                                      \tag{24}
\]
As usual regular means a non-zero-divisor on both sides.
At a subgroup \(H\le V\) we use its restriction \(I_H=\{a|_H:a\in I\}\) and require both \(D,B\) to lie in \(H\).

### Moving powers onto a finite group and a nilpotent group

Suppose \(e s\in I\) in (24).
Put \(C=C_L^{\rm f}(A)\) and \(C_1=\pi(C)\).
Here \(C\) is normal and contains \(A\) since \(A\) is normal abelian.
After replacing \(B\) by a normal subgroup of finite index and \(s\) by a regular right multiple we may assume that both \(B\) and its image in \(V/C_1\) are torsion-free nilpotent.
Indeed in a finitely generated group with a finite normal subgroup and nilpotent quotient, the torsion elements are the preimage of the finite torsion subgroup of the quotient by [C688](../claims/Yin_C_A0688_v1.md#two-group-calculations).
To find a torsion-free subgroup of finite index, first centralize the finite normal kernel by passing to its finite-index centralizer.
The resulting central extension of a nilpotent group is nilpotent.
One can then use [C583](../claims/Yin_C_A0583_v1.md#chains-for-nilpotent-groups) to pass to a torsion-free subgroup of finite index.
The same reasoning applies to the image in \(V/C_1\), by taking images of the finite kernel.
Intersect with the preimage of the subgroup there and take the normal core in the original \(B\).
Use the [finite-index denominator rule of C684](../claims/Yin_C_A0684_v1.md#passing-from-the-exclusion-to-fixed-columns) on \(s^{-1}\) in the Artinian fractions to replace \(s\) by such a right multiple, retaining \(e s\in I\).
The replacement is nonzero and regular in the new subgroup.

Now \(D\cap B=1\), and \(d q\in C_1\) with \(d\in D,\ q\in B\) holds exactly when \(d\in D_0=D\cap C_1\) and \(q\in B\cap C_1\).
Indeed the finite image of \(D\) and the torsion-free image of \(B\) in \(V/C_1\) intersect trivially.

The restricted polynomials \((u e v)|_{D_0}\) for \(u,v\in D\) generate a two-sided ideal in \(kD_0\) containing a nonzero idempotent \(e_0\).
To see this take the matrix of left multiplication by \(e\) on the free right \(kD_0\)-module \(kD\) on representatives of left cosets.
All entries have the indicated form.
This nonzero idempotent matrix rules out containment of the generated ideal in the nilpotent Jacobson radical of \(kD_0\).
By the [finite ring argument of C638](../claims/Yin_C_A0638_v1.md#the-modular-condition-and-the-special-linear-example), a suitable multiple of one of its elements is not nilpotent, and a sufficiently large multiple of an eventual period of its powers gives a nonzero idempotent.
As multiplication by elements of \(kD_0\) commutes with the restriction on the corresponding sides, there are \(g_i,h_i\in kD\) with
\[
                               \left(\sum_i g_i e h_i\right)|_{D_0}=e_0 .
\]

Lift \(e\) to an idempotent \(E'\in\mathbb Z_p D\) by [C684](../claims/Yin_C_A0684_v1.md#finite-idempotents-after-a-quotient) and take lifts \(g_i',h_i'\) over this same coefficient ring.
Set \(z=\sum_i g_i' E' h_i'\).
Lift \(s\) to \(s'\in\mathbb Z B\) and take \(c\in\mathbb Z_p L\) reducing to an element of \(J\) and projecting to \(E's'\) exactly.
This is possible since \(e s\in I\), by lifting the quotient difference divided by \(p\) and correcting by a multiple of \(p\).
Because \(D\) and \(B\) commute, \(\pi(c^m)=E'(s')^m\).

Write \(\widetilde g_i,\widetilde h_i\) for lifts of \(g_i',h_i'\) to \(\mathbb Z_p L\).
For \(m\ge1\) take \(t\in B\) such that \(u_m=(s')^m t^{-1}\) has nonzero identity coefficient modulo \(p\), by regularity.
Choose any lift \(\widetilde t\in L\) and put
\[
            b=\sum_i\widetilde g_i c^m\widetilde h_i\widetilde t^{-1},
                          \qquad f_m(b)=0,\quad\pi(b)=z u_m .           \tag{25}
\]
Here \(f_m\) denotes \(m\) times the rank at height \(m\), used on integral lifts at each finite precision.
The vanishing follows from \(f_1(c)=0\), [C673 (1)](../claims/Yin_C_A0673_v1.md#statement), the ordinary product bound and subadditivity.

### A retained idempotent

Choose a finite subgroup \(\widehat D_0\le L\) mapping onto \(D_0\).
It lies in \(C\), and exists since the preimage of a finite group under \(\pi\) is locally finite.
Lift \(e_0\) to an idempotent \(E_0\in\mathbb Z_p\widehat D_0\) by the [finite lift argument of C684](../claims/Yin_C_A0684_v1.md#finite-idempotents-after-a-quotient).
We have
\[
                   z|_{D_0}=\pi(E_0+p Z_0)
                              \quad\text{for some } Z_0\in\mathbb Z_p\widehat D_0
\]
since their reductions before the correction agree.
Choose a lift \(\widetilde z\) of \(z\) using \(E_0+p Z_0\) for the part on \(D_0\) and individual representatives for all other terms.
Lift \(u_m\) to \(\widetilde u_m\) on one representative of each degree, and write \(u=\widetilde u_m|_C\).
Then \(b'=\widetilde z\,\widetilde u_m\) satisfies
\[
                 \pi(b')=\pi(b),\qquad b'|_C=(E_0+p Z_0)u              \tag{26}
\]
by the intersection calculation in \(V/C_1\).

The subgroup generated by the support of \(u\) acts with finite image on \(A\), by the [finite-index calculation of C684](../claims/Yin_C_A0684_v1.md#finite-orbits-after-the-restrictions) since the labels are in \(C\).
Its quotient image lies in \(B\), is finitely generated nilpotent and hence finitely presented by [C688](../claims/Yin_C_A0688_v1.md#what-the-initial-restriction-must-preserve).
It follows by that same relator argument that this subgroup meets \(A\) in a finite group.
The image of \(u\) modulo \(p\) in that quotient is nonzero by the coefficient at the identity and hence regular by [C583](../claims/Yin_C_A0583_v1.md#chains-for-nilpotent-groups).
The lift is regular as well, by [C591 v2](../claims/Yin_C_A0591_v2.md#injectivity-over-a-locally-p-indicable-subgroup) for the finite \(p\)-kernel on both sides.
Thus [C683](../claims/Yin_C_A0683_v1.md#statement) gives \(f_1(u)=1\).

Take a finite \(F\le A\) normalized by \(\widehat D_0\) such that \(N_F (b-b')=0\) for \(N_F=\sum_{f\in F}f\), using (26) and taking all \(\widehat D_0\)-conjugates of the finitely many necessary differences in \(A\).
Then \(Y_0=E_0 N_F=N_F E_0\) lies on the finite subgroup \(\widehat D_0 F\le C\) and is nonzero since its projection in characteristic zero is \(|F|\pi(E_0)\).

The number of occupied degrees of \(b'\) in \(V\) is polynomially bounded in \(m\), by the nilpotent product count above on \(B\) and the fixed finite group \(D\).
Apply the [finite character choice of C686 (4)](../claims/Yin_C_A0686_v1.md#pulling-the-test-back-from-a-subgroup) to \(b'\) using \(Y_0\) in place of \(Y\) there.
Again just one label per degree is needed on \(A\).
Take the exact selector (21).
It gives \(X,Z\) over a finite cyclotomic coefficient ring, with \(X\) supported in \(A\) centralizing \(\widehat D_0 F\), \(Y=Y_0 X\ne0\) and
\[
                            X b' Z=p^d X(b'|_C),
                               \qquad d<m
\]
for large \(m\).
Consequently
\[
 \begin{aligned}
           Y b Z &= E_0 X N_F b' Z\\
                 &= p^d E_0 N_F X(E_0+p Z_0)u\\
                 &= p^d Y(1+p Z_0)u .
 \end{aligned}
\]
The first equality uses the cancellation by \(N_F\), and the last uses \(Y E_0=Y\).
Right multiplication by \((1+p Z_0)u\) preserves all ranks by its full first rank as in [C680](../claims/Yin_C_A0680_v1.md#ranks-on-the-larger-ring).
Using (25) as in the power comparison gives \(f_{m-d}(Y)=0\) and \(f_{n+m-d}(Y)\le f_n(Y)\) for every \(n\ge1\).
This is impossible by finite support and \(Y\ne0\), exactly as in (22).
It proves (24).

### Maintaining commutation throughout the series

In the [induction of C688](../claims/Yin_C_A0688_v1.md#induction-along-the-normal-series), replace the exclusion there at each subgroup \(H\) by (24) for \(I_H\).
The group calculations are unchanged.
Here are all changes to the ideal argument.

For the [zero radical restriction of C684](../claims/Yin_C_A0684_v1.md#the-case-of-zero-jacobson-radical), require the chosen finite-index subgroup of the normal group to centralize also a finite generating set of \(B\).
This is possible since \(B\) lies inside the retained subgroup.
For the [quasisimple restriction of C684](../claims/Yin_C_A0684_v1.md#commuting-quasisimple-groups), require the selected components to be fixed pointwise by those generators as well.
Only finitely many further components are excluded.
In both cases the proof gives the nonzero idempotent \(z e\) of C684 on a finite subgroup still commuting with \(B\).
Thus the prohibited product with \(s\) would pull back to one before restriction.

For [C688 (2)–(3)](../claims/Yin_C_A0688_v1.md#restriction-detected-in-finitely-generated-groups), require the chosen finite-index subgroup \(L_0\) there to centralize also the generators of \(B\).
Each generator is retained in the sense of C688 (2), so the finite orbit proof there gives the needed finite-index centralizer in the finitely generated group of the column construction.
This yields a regular multiplier \(w\in kL_0\), where \(L_0\) has finite normal subgroup and finitely generated nilpotent quotient.
It centralizes \(D\) and \(B\).
Then \(L_0 B\) is a finitely generated group with finite normal subgroup and nilpotent quotient, since it is an image of the direct product of two such groups.
The element \(w s\) is regular there by coset decomposition of each factor.
The same \(D\) centralizes \(L_0 B\), so \(e(w s)\) contradicts (24) before restriction.
At a limit the groups \(D,B\) are both contained in all earlier groups, and the same finite support argument applies.

In the final subgroup of the induction every finitely generated subgroup \(B\) is finite by finitely generated abelian.
For its intersection ideal, nonnilpotence would give a product \(e s\) by [C683 (3)](../claims/Yin_C_A0683_v1.md#artinian-fractions-and-the-finite-normal-subgroup), with \(e\) supported on the finite normal torsion subgroup of \(B\).
By the same denominator rule as before, right multiply so \(s\) lies in the group algebra of its finite-index centralizer in \(B\), remaining regular there.
This is precisely a forbidden product in (24).
Thus the intersection ideal is nilpotent and the [finite column compression of C684](../claims/Yin_C_A0684_v1.md#passing-from-the-exclusion-to-fixed-columns) gives the desired exclusion over \(I\) on \(V\).
It lifts to \(J\cap kL\) by [C591 v2](../claims/Yin_C_A0591_v2.md#injectivity-over-a-locally-p-indicable-subgroup) since \(A\) is locally finite of \(p\)-power orders.
This proves the local series criterion.

This argument uses a single abelian \(p\)-kernel before the series on its quotient.
Once this kernel has been projected away, the image ideal is known to satisfy (24).
The proof does not provide a compatible family of ranks on the quotient with that ideal in the first rank kernel.
Thus this argument alone does not iterate the projection step on an arbitrary number of layers.


## A central series inside the local normal primary subgroup

The preceding local criterion extends to a locally finite hypercentral \(p\)-group in place of its abelian subgroup \(A\).
We prove this directly on the original rank family.
There are two points about the powers of a lift.
At every stage the left multiplier can be required to kill all differences between labels of that power having the same degree in the final quotient by the \(p\)-group.
Moreover only logarithmically many successive restrictions can remove a visible degree, even for an ordinal series of unrestricted length.

### Local assertion

Use the notation of (24), with \(A\) now a locally finite normal \(p\)-subgroup of \(L\le U\) admitting a continuous increasing series
\[
  1=A_0\le\cdots\le A_\lambda=A,\qquad
  A_\alpha\triangleleft L,\qquad
        A_{\alpha+1}/A_\alpha\ \le Z(A/A_\alpha).                       \tag{27}
\]
In particular a hypercentral \(A\) works, by its upper central series, characteristic in \(A\).
Take any first rank \(\rho=f_1\) on \(kU\), \(k=\mathbb F_p\), of a compatible family as in [C663](../claims/Yin_C_A0663_v1.md#statement) for \(D(U)\), and let \(J=\ker\rho\).
As before \(f_n\) is \(n\) times the rank at height \(n\).
Write \(\pi:L\to V=L/A\).
Then \(I=\pi(J\cap kL)\) satisfies (24) on \(V\).

The rest of the [series argument of C688](../claims/Yin_C_A0688_v1.md#induction-along-the-normal-series) with the commuting supports specified after (24) is unchanged.
In particular suppose \(D(G)\), and for each finite subset of the sofic radical \(S\) there is a subgroup \(L\le S\) containing it for which \(A\) is its largest normal locally finite \(p\)-subgroup, (27) holds, and \(L/A\) has a continuous increasing normal series of locally nilpotent or locally finite factors.
Then \(k'G\) is stably finite for every field \(k'\) of characteristic \(p\).
The quotient has no nontrivial normal locally finite \(p\)-subgroup by maximality and the [extension observation of C688](../claims/Yin_C_A0688_v1.md#what-the-initial-restriction-must-preserve).
Injectivity lifts through \(A\) by [C591 v2](../claims/Yin_C_A0591_v2.md#injectivity-over-a-locally-p-indicable-subgroup), and the [compression of C683](../claims/Yin_C_A0683_v1.md#the-fixed-column-over-the-sofic-radical) applies to that finite subset test.
No normal series in the whole of \(S\) is required in this assertion.

### Restrictions containing the entire primary subgroup

Use the [subgroups of C686](../claims/Yin_C_A0686_v1.md#passing-through-an-increasing-series) on the series (27), starting at \(L_0=L\).
Here every \(L_\alpha\) contains the whole of \(A\).
Indeed if \(L_\alpha\) contains \(A\), put \(V_\alpha=L_\alpha/A_\alpha\) and restrict in this group to
\[
                  C_\alpha=C_{V_\alpha}^{\rm f}(A_{\alpha+1}/A_\alpha).
\]
Its preimage \(L_{\alpha+1}\) contains \(A\) by centrality in (27).
Pass from the restricted group to \(V_{\alpha+1}=C_\alpha/(A_{\alpha+1}/A_\alpha)\).
At limits take intersections of the \(L_\alpha\)'s.
All \(L_\alpha\) are normal in \(L\), and every finitely generated subgroup of \(L_\lambda\) acts with finite orbits on \(A\) by the [orbit induction in C686](../claims/Yin_C_A0686_v1.md#from-the-series-to-stable-finiteness).
Set \(H_\alpha=L_\alpha/A\le V\), so \(V_\lambda=H_\lambda\).

For a finite \(b\in\mathbb Z_p L\), write \(b_\alpha\) for its restriction to \(L_\alpha\) projected to \(V_\alpha\).
Fix the finite set
\[
         \mathcal D_b=\{g h^{-1}:g,h\in\operatorname{supp} b,\
                                          \pi(g)=\pi(h)\}\subseteq A .
\]
All these differences are present at every stage, through their images \(\delta_\alpha\) in \(V_\alpha\) for \(\delta\in\mathcal D_b\).
We consider data of [C686 (3)](../claims/Yin_C_A0686_v1.md#finite-coefficients-and-a-test-at-a-prescribed-precision) on \(V_\alpha\) of the form
\[
 \begin{split}
   Y b_\alpha W&=p^d Y(s_\alpha+p r),\qquad 0\ne Y\in O F,\quad
                       F\le V_\alpha\text{ finite},\\
   Y(\delta_\alpha-1)&=0\qquad(\delta\in\mathcal D_b).                  \tag{28}
 \end{split}
\]
Here \(O\) is a finite coefficient ring extension of \(\mathbb Z_p\) by roots of unity as in C686, \(W\in O V_\alpha,\ d\ge0\), and \(r\) may lie in its \(p\)-adic completion.
The elements \(s_\alpha\) are the images of one fixed \(s_0\in\mathbb Z_p L_\lambda\) with \(f_1(s_0)=1\).
We allow enlargements of \(O\) at any step, using the same multiplication matrices as in C686.

Call a successor step \(\alpha\to\alpha+1\) relevant to \(b\) when some element of \(\operatorname{supp}\pi(b)\) belongs to \(H_\alpha\setminus H_{\alpha+1}\).
Write \(r_\alpha\) for the number of such steps with starting index less than \(\alpha\).
It is finite since the support is finite and the subgroups decrease.
Let \(s_b=|\operatorname{supp}\pi(b)|\).
By (21) let \(d_b\) be an upper bound on the cost for separating at most \(s_b\) nontrivial characters from the identity, so \(d_b=O_p(\log^2(2+s_b))\).

We claim that if \(f_m(b)=0\), then (28) is impossible whenever
\[
                               d+r_\alpha d_b <m .                     \tag{29}
\]
At stage zero this is the [two-height test of C686](../claims/Yin_C_A0686_v1.md#finite-coefficients-and-a-test-at-a-prescribed-precision) using only \(f_{d+1}(b)=0\), which follows by monotonicity.
The additional annihilations do not weaken that contradiction.

At a successor pull any proposed data on \(V_{\alpha+1}\) back first to \(C_\alpha\) by the [quotient calculation of C686](../claims/Yin_C_A0686_v1.md#pulling-the-test-back-from-a-quotient).
The data there concern \(b_\alpha|_{C_\alpha}\).
Preserve the second line of (28) in this pullback.
Indeed for the finite lift \(Y'\) of the later \(Y\), each \(Y'(\delta_\alpha-1)\) projects to zero, so enlarge the finite subgroup of the quotient kernel used for the left group sum to annihilate these finitely many additional terms.
The new \(Y\) is still nonzero by projection in characteristic zero.
The group supporting it stays finite and the exponent \(d\) is unchanged.

Now \(Y\) lies on a finite subgroup of \(C_\alpha\) and satisfies \(Y(\delta_\alpha-1)=0\).
Collect \(b_\alpha\) by degree in \(H_\alpha\) and place each collected coefficient on one of its original labels in \(V_\alpha\), dropping zero sums.
Call the result \(b'\).
Any two labels of \(b_\alpha\) in the same degree have representatives in the support of \(b\) differing on the left by an element of \(\mathcal D_b\).
Hence
\[
               Y b_\alpha=Y b',\qquad
               Y(b_\alpha|_{C_\alpha})=Y(b'|_{C_\alpha}).
\]
For the second identity membership in \(C_\alpha\) depends only on the degree since \(A/A_\alpha\le C_\alpha\).
Also the projection of \(b_\alpha\) to \(H_\alpha\) is exactly \(\pi(b)|_{H_\alpha}\).
If the step is not relevant all remaining labels are retained, so (28) already holds before restriction with the same \(d\).

Otherwise use the [character choice of C686 (4)](../claims/Yin_C_A0686_v1.md#pulling-the-test-back-from-a-subgroup) on the finite support of \(b'\) with its prescribed \(Y\), and the exact selector (21).
It gives \(X,Z\) supported in \(A_{\alpha+1}/A_\alpha\), with \(X\) commuting with the group supporting \(Y\), \(Y X\ne0\), and
\[
                         X b' Z=p^c X(b'|_{C_\alpha}),\qquad c\le d_b .
\]
The cost is bounded in terms of \(s_b\) alone.
Using commutation and the two identities for \(Y\) gives
\[
             (X Y)b_\alpha (Z W)=p^{c+d}(X Y)(s_\alpha+p r)
\]
for the corresponding \(r\).
The multiplier \(X Y\) still annihilates all indicated differences on its right.
Its support is in a finite group since the two finite supporting groups commute.
This proves the successor step by induction since \(c\le d_b\) and the count drops by one on going back through this relevant step.

At a limit the finite data (28) lift to some earlier stage as in [C686](../claims/Yin_C_A0686_v1.md#passing-through-an-increasing-series).
One uses the first form of C686 (3) with the finite truncation of the annihilated vector, retaining the group table supporting \(Y\), while checking the divisibility only modulo \(p^{d+1}\).
The second line of (28) adds just finitely many exact products of representative labels with the fixed elements of \(\mathcal D_b\).
These equalities already hold sufficiently late before the limit, since the kernels of projection increase by unions.
The count \(r_\alpha\) cannot increase on passing back.
This finishes the proof of (29).

### Counting the relevant steps

Suppose now that \(e s\in I\) in (24).
Perform the finite-index reduction and the compression of the finite idempotent from (25), using \(H_\lambda\triangleleft V\) in place of \(C_1\).
This uses only that the group \(B\) of (24) is finitely generated with a finite normal subgroup and nilpotent quotient, and that \(D\) centralizes \(B\).
Thus \(B\) and its image in \(V/H_\lambda\) can be taken torsion-free nilpotent, and \(D_0=D\cap H_\lambda\).
For each \(m\) we get a finite \(b=b(m)\in\mathbb Z_p L\) with
\[
       f_m(b)=0,\qquad \pi(b)=z u_m,\qquad
       u_m=(s')^m t^{-1},\qquad
       z\in\mathbb Z_p D,\quad 0\ne e_0=\overline{z|_{D_0}}=e_0^2 .
\]
Here \(s'\in\mathbb Z B\) is fixed, and \(t\in B\) is an occupied degree of \((s')^m\) with nonzero coefficient modulo \(p\).
In particular \(\operatorname{supp}\pi(b)\) lies in a ball of radius \(O(m)\) in the fixed group \(D B\).
By the nilpotent product count from the power comparison and finiteness of \(D\), this group has polynomial ball growth.
Thus \(s_b\) is polynomially bounded in \(m\).

Write \(r=r_\lambda\).
List the relevant steps in increasing order and choose one lost degree \(q_i\) at each step from \(\operatorname{supp}\pi(b)\).
The \(2^r\) products over all ordered subsequences of \(q_1,\ldots,q_r\) are distinct.
Indeed at the first differing choice cancel the common prefix.
The later choices all lie in the subgroup just after that step, and the degree lost at it does not.
For \(r>0\) these products are in a ball of radius \(O(m r)\) of the same group \(D B\).
Therefore
\[
                    2^r\le C(1+m r)^a,\qquad
                    r=O(\log(2+m)),\qquad
                    r d_b=O_p(\log^3(2+m)).
\]
For the middle bound take logarithms and absorb \(a\log(1+r)\) into \(\tfrac12 r\log 2\) plus a constant.
All group and support constants are fixed before varying \(m\).

Finally
\[
            b_\lambda=(z|_{D_0})\,u,\qquad
                u=u_m|_{B\cap H_\lambda}
\]
because the images of \(D,B\) in \(V/H_\lambda\) intersect trivially.
The reduction of \(u\) is nonzero by its identity coefficient.
Choose a lift \(s_0\in\mathbb Z L_\lambda\) of \(u\) using one representative per degree in its support.
The group generated by these representatives projects to a finitely generated torsion-free nilpotent subgroup, hence to a finitely presented group by [C688](../claims/Yin_C_A0688_v1.md#what-the-initial-restriction-must-preserve).
The kernel in \(A\) is finite by the finite orbit property of \(L_\lambda\) and the same finite relator argument there.
Thus \(f_1(s_0)=1\) by the injectivity criterion of [C591 v2](../claims/Yin_C_A0591_v2.md#injectivity-over-a-locally-p-indicable-subgroup) on the finite \(p\)-kernel, the domain calculation on the quotient and the regular element conclusion of [C683](../claims/Yin_C_A0683_v1.md#statement).

Lift \(e_0\) to an idempotent \(Y\in\mathbb Z_p D_0\) by [C684](../claims/Yin_C_A0684_v1.md#finite-idempotents-after-a-quotient).
Then \(Y b_\lambda=Y(u+p r')\) for an integral \(p\)-adic polynomial \(r'\).
All differences in \(\mathcal D_b\) have trivial image at this last stage.
Thus (28) holds there with \(W=1,\ d=0\).
For large \(m\) this contradicts (29) since \(r_\lambda d_b<m\).
This proves (24) under (27), and the local assertion follows.

The centrality inside \(A\) at each step of (27) has a specific use.
It ensures that any labels with the same final quotient degree remain together under every restriction.
For a general abelian series normal in \(L\), the subgroup \(C_\alpha\) can separate labels in one such degree, so the two identities after collecting \(b_\alpha\) are not justified.
The different [argument of C686](../claims/Yin_C_A0686_v1.md#passing-through-an-increasing-series) for families already vanishing at every precision uses only normal abelian layers.


### A condition on the action inside the primary subgroup

The same local argument works if the centrality in (27) is replaced by the two requirements
\[
  A_{\alpha+1}/A_\alpha\ \text{abelian},\qquad
  [A_{\alpha+1}/A_\alpha:C_{A_{\alpha+1}/A_\alpha}(g)]<\infty
                              \quad(g\in A).                           \tag{30}
\]
Indeed the second requirement gives \(A/A_\alpha\le C_\alpha\) whenever \(A\le L_\alpha\).
This is precisely the containment used to keep \(A\) in all the restricted groups.
The character selection then needs just the first requirement and local finiteness of the layer, and the later orbit proof is unchanged.

Even an ambient finitely generated solvable group with a metabelian normal locally finite \(p\)-subgroup need not admit such a first layer.
Take the regular restricted wreath products
\[
      B=C_p\wr\mathbb Z,\qquad
      L=C_p\wr B,\qquad
      N=C_p^{(\mathbb Z)}\le B,\qquad
      M=C_p^{(B)}\le L .
\]
Thus \(L=M\rtimes B\) and \(A=M\rtimes N\) is the largest normal locally finite \(p\)-subgroup of \(L\).
In fact \(A\) is locally finite by extension of two locally finite groups and \(L/A=\mathbb Z\).
The groups are finitely generated at each wreath step since a single lamp and generators of the acting group suffice.
Both \(M\) and \(A\) are normal in \(L\), and \(1\le M\le A\) has abelian factors.

For any nontrivial \(D\triangleleft A\) the intersection \(D\cap M\) is nontrivial.
Otherwise \(D\) centralizes \(M\), whereas the action of \(N\) on the lamps of \(M\) is faithful, so \(C_A(M)=M\).
Take \(0\ne v\in D\cap M\) in additive coordinates and choose \(u\in N\) with \(u v\ne v\), possible since \(v\) has finite support and \(N\) acts freely on \(B\) by translations.
Because \(N\) is abelian, the image of \(u-1\) on \(D\cap M\) contains every \(N\)-translate of \((u-1)v\).
There are infinitely many such translates by finite support.
Thus \(C_D(u)\) has infinite index in \(D\), failing the second requirement of (30) for any nontrivial candidate for the first layer.
This is a failure of that hypothesis for the local first rank calculation.
For the whole group as sofic radical the [solvable case of C688](../claims/Yin_C_A0688_v1.md#solvable-groups-and-local-finiteness-at-the-bottom-of-the-series) still applies through families vanishing at every precision.


### Combining the two obstructions in one finitely generated group

In the last example \(L=A\rtimes\mathbb Z\), so the separate [split extension argument of C683](../claims/Yin_C_A0683_v1.md#a-finite-norm-for-the-normal-subgroup) already treats fixed columns in the first rank kernel.
One can also arrange the failure of (30) together with the absence of a subgroup lifting the quotient with bounded finite subgroup orders.

Indeed take \(B\) to be the affine group generated by \(x,y\) in the three-term construction above, with \(N\) the translations by \(k[X^{\pm1},Y^{\pm1}]\).
Take \(L=C_p\wr B\), \(M=C_p^{(B)}\), \(A=M\rtimes N\).
This is a finitely generated solvable group \(L\) with \(A\) its largest locally finite subgroup since \(L/A=\mathbb Z^2\) and \(A\) is locally finite by extension.
The same disjoint translate argument applies verbatim because \(N\) is again infinite abelian and acts freely by translations on \(B\).
Thus the metabelian subgroup \(A\) admits no nontrivial first layer satisfying (30).
If \(L=R Q\) with \(R\) locally finite normal and \(Q\) of bounded finite subgroup orders, then \(R\le A\) and \(Q\) maps onto \(L/A\).
The subgroup \(Q\cap M\) is locally finite of bounded finite subgroup orders, hence finite.
The image of \(Q\) in \(B=L/M\) therefore still has bounded finite subgroup orders by taking preimages of finite subgroups.
But that image maps onto \(B/N=\mathbb Z^2\), contrary to the affine calculation.
Since \(L\) is finitely generated, a cover of its finite subsets by subgroups of either indicated form would have to contain \(L\) itself.

The group therefore tests the step from true rational kernels to arbitrary first rank kernels.
For a sofic radical of this form the [solvable argument of C688](../claims/Yin_C_A0688_v1.md#solvable-groups-and-local-finiteness-at-the-bottom-of-the-series) is available.
No failure of a fixed column assertion, of stable finiteness or of the determinant bound is claimed.
