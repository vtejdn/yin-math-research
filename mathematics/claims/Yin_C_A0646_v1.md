---
author: Yin
---

# Removing torsion-free elementary amenable multipliers from the determinant bound

A delegated researcher for Yin developed this project deduction on 15 December 2026 UTC for [A0008](../tasks/Yin_T_A0008_v2.md#contract) and [S37](../strategies/Yin_S_A0037.md#route).
It extends the coefficient isolation of [C638](Yin_C_A0638_v1.md#obtaining-one-nonzero-coefficient-modulo-the-prime) to Følner sets.
The subgroup that supplies the multipliers can have exponential growth.
We need a bound on the size of the sets used for high powers only when the multiplier group has nilpotency class at most two.
For a different family of groups the rigid stabilizers of open sets give commuting cyclic groups inside the original group.
Both methods yield sufficient conditions for evaluation faithfulness from one copy of the group.

## Statement

Fix a prime \(p\).
On any discrete group \(U\) use the [logarithmic determinant](../tasks/Yin_T_A0008_v2.md#original-question) \(\mathcal P_U\) of left convolution with zero singular values omitted, the regular trace summed on matrix diagonals and the trace of the range projection for rank.
Let \(A\) be a subring satisfying
\[
  \mathbb ZU\subseteq A\subseteq\mathbb Z[1/p]U,\qquad A^*=A,\qquad
                   \mathcal P_U(Y)\ge0\quad(Y\in M_n(A),\ n\ge1).
                                                                    \tag{1}
\]
For \(V\le U\) let \(a|_V\) retain the terms of \(a\) supported in \(V\) and put
\[
                     A_V=\mathbb ZV[\,a|_V:a\in A\,].
\]
The following assertions hold.

* For a torsion-free elementary amenable normal subgroup \(K\) of \(U\), put
  \[
               C=\{g\in U:[K:C_K(g)]<\infty\}.
                                                                    \tag{2}
  \]
  Then (1) holds for \(C,A_C\).
  The quotient \(C/C_U(K)\) is torsion-free abelian.
  In particular \(C=C_U(K)\) when \(K\) has unique roots, meaning \(a^m=b^m\) implies \(a=b\) for \(m\ge1\).
* For every torsion-free elementary amenable subgroup \(L\le U\), even without normality, one has
  \[
                          A\cap\mathbb QL=\mathbb ZL .                 \tag{3}
  \]
* More generally suppose \(L,H\le U\) commute elementwise, \(L\) is torsion-free elementary amenable, and \(y_1,\ldots,y_r\in\mathbb Z[1/p]H\) form a list closed under the involution.
  If
  \[
               w\in\mathbb ZL\setminus p\mathbb ZL,\qquad
                                w y_i\in A\quad(1\le i\le r),          \tag{4}
  \]
  then (1) holds for \(H,\mathbb ZH[y_1,\ldots,y_r]\).
  The intersection \(H\cap L\) may be nontrivial.

### Actions on Hausdorff spaces

Let \(U\) act by homeomorphisms on a Hausdorff space \(X\) with kernel \(H\).
For a subgroup \(B\le U\) the **rigid stabilizer** in \(B\) of an open set \(V\) is
\[
           \operatorname{Rist}_B(V)=
                \{b\in B:b x=x\text{ for every }x\in X\setminus V\}.
\]
A faithful action of \(B\) is **micro-supported** if \(\operatorname{Rist}_B(V)\ne\{1\}\) for every nonempty open \(V\).
We use the terminology of [Le Boudec and Matte Bon, Section 2.1, p. 565](../literature/pdf/LBMB18.pdf#page=11) for arbitrary cardinality.
The source assumes countability there.

Suppose some normal subgroup \(B\trianglelefteq U\) acts faithfully and is micro-supported in this action.
Then every \(\operatorname{Rist}_B(V)\) for nonempty open \(V\) contains either an element of infinite order or elements of arbitrarily large finite order.
Moreover (1) passes to \(H,A_H\).
In particular, for a faithful micro-supported action of \(U\) itself, (1) forces \(A=\mathbb ZU\).

### Consequences for one group

Let \(D(G)\) mean (1) on the integral group ring of \(G\).
Recall the [completion and evaluation of C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse).
Here \(\mathrm{EF}_p(G)\) requires every square integral pivot invertible modulo \(p\) to be invertible in the affiliated algebra and all scalar rational expressions with these pivots to have identical zero tests there and in the completion at \(p\).
Use \(\mathrm{EF}(G)\) for this assertion at all primes and \(\mathrm{SF}_+(G)\) for stable finiteness of the group algebra over every prime field of positive characteristic.

Suppose \(D(G)\) holds and let \(S\) be the intersection of kernels of maps from \(G\) to sofic groups.
For a fixed \(p\), start at either \(U=G\) or \(U=S\).
At a successor step one may pass to (2), to the kernel in the preceding action criterion or to the centralizer in [C638 (1)](Yin_C_A0638_v1.md#statement) under its own hypotheses at \(p\).
At a limit take the intersection of all previous groups.
If a torsion-free elementary amenable group is reached, \(\mathrm{EF}_p(G)\) holds.

In particular each of the following conditions on \(U=G\) or \(U=S\) suffices for both \(\mathrm{EF}(G)\) and \(\mathrm{SF}_+(G)\).

* A torsion-free elementary amenable normal subgroup \(K\) has torsion-free elementary amenable centralizer \(C_U(K)\).
  This includes \(S\) itself torsion-free elementary amenable, taking \(U=S\) and \(K=\{1\}\).
* The group \(U\) has a faithful micro-supported action by homeomorphisms on a Hausdorff space.

No higher direct power is assumed to satisfy the determinant bound.
This leaves the unrestricted single-group implication, direct-product permanence and the converse questions of A0008 open.

## Argument

### Exact isolation using Følner sets

In this step \(K\trianglelefteq U\) need only be amenable.
Use the right Følner condition, so for a finite set of right translations and any positive tolerance there is a nonempty finite set with relative symmetric differences smaller than the tolerance.
Write \(C\) as in (2).
It is a subgroup because the pointwise centralizers of two elements have intersection of finite index in \(K\) if both have finite index.
It is normal in \(U\) since \(K\) is normal.

Take a finite list \(a_i\in\mathbb Q U\) and any auxiliary finite subset of \(C\).
A bar denotes reduction modulo \(p\) on integral group-ring elements.
There are integers \(n_j\) and elements \(u_j,t_j\in K\) such that
\[
       \sum_j n_j u_j a_i t_j = w(a_i|_C)\quad\text{for all }i,
       \qquad w\in\mathbb ZL\setminus p\mathbb ZL ,                   \tag{5}
\]
where \(L\le K\) has finite index and commutes with the auxiliary set and with the supports of every \(a_i|_C\).
If \(b\in\mathbb Z C\) is prescribed with \(\bar b\ne0\) modulo \(p\), we can also require \(\bar w\bar b\ne0\).
There is no assertion that \(u_j,t_j\) commute with the terms outside \(C\).

To prove this choose \(g_1=1,g_2,\ldots,g_s\) representing the distinct cosets \(g_i C\) meeting the supports, including \(C\) even if necessary as an extra coset.
Write \(\alpha_i(t)=g_i t g_i^{-1}\).
For every listed label \(g_i c\), require \(L\) to centralize \(c\).
Impose the same requirement on the auxiliary set and on \(\operatorname{supp} b\), using \(b=1\) if none was specified.
The intersection in \(K\) of these finitely many centralizers works.
Set \(L'=\bigcap_i\alpha_i^{-1}(L)\), again of finite index in \(K\) and contained in \(L\).
For \(t\in L'\) and any listed \(g_i c\),
\[
                  u(g_i c)t= u\alpha_i(t)g_i c,\qquad
                              \alpha_i(t)\in L .
\]
Thus we seek integral combinations of the tuples \((u\alpha_i(t))_{i=1}^s\), for \(u\in L,\ t\in L'\), with every component after the first exactly zero and with first component \(w\) satisfying \(\bar w\bar b\ne0\).

For \(s=1\) the identity tuple suffices.
Otherwise the equalizer of \(\alpha_i,\alpha_j\) in \(K\) has infinite index whenever \(i\ne j\), since it equals \(C_K(g_j^{-1}g_i)\).
Its intersection with \(L'\) has infinite index in \(L'\).
For any positive integer \(r\) choose \(t_1,\ldots,t_r\in L'\) with the \(r\) values \(\alpha_i(t_l)^{-1}\alpha_j(t_l)\) distinct for each pair \(i\ne j\).
For an index \(l\) under consideration and an earlier \(l'\), each forbidden equality says that \(t_l t_{l'}^{-1}\) lies in the equalizer.
Finitely many such cosets cannot cover \(L'\), by B. H. Neumann's coset covering lemma as cited in [C638](Yin_C_A0638_v1.md#decision-reviewed-centralizer-restriction).
For the present case one can count directly.
Subgroups inherit the right Følner condition by splitting a sufficiently invariant set into left cosets and taking a component with small total relative error.
For a list of \(n\ge1\) forbidden right cosets in \(L'\), take \(2n\) disjoint right translates of each individual coset.
Choose a right Følner set in \(L'\) with relative symmetric differences less than \(1/(2n)\) for all these translations.
For each forbidden coset the fraction of the Følner set lying in it is less than \(1/n\).
Indeed the fractions lying in the \(2n\) translates sum to at most one and each differs from the original fraction by less than \(1/(2n)\).
Thus the list cannot cover.

Let \(D=\operatorname{supp}\bar b\).
Fix \(0<\delta<1/|D|\).
Choose \(0<\epsilon<1\) and then \(r\) with \(s(\epsilon+(1-\epsilon^{s-1})^r)<\delta/2\).
Use \(E=\{\alpha_i(t_l):1\le i\le s,\ 1\le l\le r\}\subseteq L\).
Take a finite right Følner set \(F\) in \(L\) for these elements, with errors small enough that
\[
   X=F\cup FE,\qquad X_0=F\cap\bigcap_{e\in E}Fe,\qquad
                              s|X\setminus X_0|<\delta |X|/2 .
\]
Such sets exist by summing the finitely many symmetric differences.

Use the tuples for \(u\in F,\ t=t_l\) as columns on \(s\) copies of \(X\).
At a coordinate \((i,x)\) with \(x\in X_0\) the \(r\) columns through it have \(u=x\alpha_i(t_l)^{-1}\).
Outside that coordinate their supports are disjoint by the choice of the \(t_l\).
Mark all coordinates independently with probability \(\epsilon\), then add the coordinates outside \(X_0\) in each part and those inside for which no column through them has every other coordinate originally marked.
At an interior coordinate the probability that every column fails this test is \((1-\epsilon^{s-1})^r\) by disjointness.
Thus the expected final size is bounded by
\[
           s|X|\big(\epsilon+(1-\epsilon^{s-1})^r\big)
                    +s|X\setminus X_0|<\delta |X|.
\]
As in [C638 (4)](Yin_C_A0638_v1.md#obtaining-one-nonzero-coefficient-modulo-the-prime), a vector over \(\mathbb F_p\) orthogonal to the columns is determined by the marked coordinates.
At each unmarked coordinate the orthogonality equation for a chosen column expresses its value as the negative sum of the originally marked values on the rest of that column.
Choosing a marking of size below this expectation bound shows that the rank is greater than \((s-\delta)|X|\).

Now right multiply the first component of every column by \(b\), allowing the output coordinates there to range in \(X\operatorname{supp} b\).
Modulo \(p\) this map on the first component has rank at least \(|X|/|D|\).
Indeed the translates \(x\bar b\) cover at least \(|X|\) coordinates, and a basis chosen among them must cover the same coordinates.
The map on the full column space thus loses at most \(|X|-|X|/|D|\) dimensions.
The new column rank is therefore greater than \((s-1)|X|\).
Select more than \((s-1)|X|\) independent columns modulo \(p\).
On just the last \(s-1\) components they have a nontrivial rational dependence.
Clear denominators and divide by the greatest common divisor to make this dependence primitive integral.
Its reduction is nonzero, so the first component after right multiplication is nonzero modulo \(p\), while the last components vanish over the integers.
Using the same combination before right multiplication gives precisely (5).

### Multipliers of nilpotency class at most two

We first prove the implication from (4) when \(L\) is torsion-free with \([L,L]\subseteq Z(L)\).
Shrink \(L\) to the subgroup generated by the support of \(w\).
The [division argument of C583](Yin_C_A0583_v1.md#division-rings-and-coefficient-maps) and its [cyclic series for torsion-free nilpotent groups](Yin_C_A0583_v1.md#chains-for-nilpotent-groups) give two facts.
The group algebra \(\mathbb F_p L\) is a domain, and every nonzero element of \(\mathbb ZL\) acts injectively on \(\ell^2(L)\).
The latter also gives injectivity on \(\ell^2(U)\) by the right coset decomposition.
For the analytic assertion C583 uses [JZLA20, Corollary 6.3](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) on locally indicable groups.

Take \(Y\in M_n(\mathbb ZH[y_1,\ldots,y_r])\) and \(T=Y^*Y\).
Fix \(a,d\ge1\) with \(p^a T\) integral and with expressions for the entries of \(T\) using at most \(d\) factors from the list in each monomial.
Since \(L\) commutes with \(H\), (4) gives for \(m\ge1\)
\[
         c T^m\in M_n(A)
         \quad\text{if}\quad c\in(\mathbb ZL)w^{dm}+p^{am}\mathbb ZL.
                                                                    \tag{6}
\]
Indeed \(w^{dm}\) allows one copy of \(w\) for each listed factor in a monomial of \(T^m\).
The other summand clears the denominators directly.

Let \(B_j\) be the balls of a finite symmetric generating set of \(L\) containing \(1\) and \(\operatorname{supp}w\).
There are constants \(C_0,k\) such that \(|B_j|\le C_0(j+1)^k\).
In fact sort each word by the order of the finite generating list.
Each interchange contributes a central commutator of two generators, and at most \(j^2\) interchanges suffice.
The counts of each letter and of each commutator thus have polynomially many possibilities in total.

For every \(m\) choose \(j\in\{0,dm,2dm,\ldots,(m-1)dm\}\) with
\[
                    \frac{|B_{j+dm}|}{|B_j|}\le |B_{dm^2}|^{1/m}.
\]
This follows by multiplying the \(m\) ratios.
Write \(F=B_{j+dm}\), \(b=|F|\) and \(\eta=1-|B_j|/b\).
Then \(\eta\rightarrow0\) and \(\log b=o(m)\).
Here \(\mathbb Z F\) denotes the additive span of the labels in \(F\).
The vectors \(u w^{dm}\) for \(u\in B_j\) lie in \(\mathbb Z F\) and are independent modulo \(p\) by the domain property.
By an invertible minor modulo \(p^{am}\), their span together with \(p^{am}\mathbb Z F\) has index at most \(p^{am\eta b}\) in \(\mathbb Z F\).
Two vectors with coordinates between \(0\) and \(\lfloor p^{am\eta}\rfloor\) inclusive therefore have a nonzero difference \(c_m\) in that span.
This is the [lattice count of C638](Yin_C_A0638_v1.md#the-logarithm-on-the-centralizer), now on varying finite sets.
By (6) we have
\[
                c_m T^m\in M_n(A),\qquad
                          \|c_m\|\le b p^{am\eta}=\exp(o(m)).
\]

The scalar matrix \(c_m I_n\) commutes with \(T\) and its adjoint does too.
Since \(c_m\) is injective, \(|c_m T^m|=|c_m| T^m\) has the same support as \(T\).
In the joint spectral calculus for \(|c_m|\) and \(T\), on that support the logarithm is at most \(\log\|c_m\|+m\log T\).
Hence
\[
      0\le \mathcal P_U(c_m T^m)
          \le \operatorname{rk}_H(T)\log\|c_m\|+m\mathcal P_H(T).
\]
Here and throughout, the trace on a subgroup is the restriction of the ambient trace by right coset decomposition.
Dividing by \(m\) gives \(\mathcal P_H(T)=2\mathcal P_H(Y)\ge0\).
This permits a common central subgroup of \(H\) and \(L\), even when \(Y\) is singular.

### Removing the elementary amenable multiplier

The elementary amenable groups form the smallest class containing the finite and abelian groups and closed under subgroups, quotients, extensions and directed unions.
For comparison, [C456](Yin_C_A0456_v1.md#ranks-over-an-elementary-amenable-quotient) uses the hierarchy in [Linnell and Schick, proof of Lemma 2.5](../literature/pdf/LS07--arxiv-v5.pdf#page=7).
We use the following refinement and include the verification.
Start with the trivial group.
At a successor stage retain preceding groups and allow directed unions of preceding groups and extensions with preceding kernel and **either finite or abelian quotient**.
At limits take the union of the classes.
Each stage is closed under subgroups and quotients by induction, intersecting with an increasing family or taking images, and using the induced kernel and quotient in an extension.
For a directed family the intersections and images are still directed.
The union of all stages allows directed unions since the stages of any set of groups have an ordinal bound.
It is closed under arbitrary extensions within the class by induction on the stage of the quotient.
Indeed for a directed union take inverse images, and for a quotient which is an extension take the inverse image of its preceding kernel first.
One further finite or abelian extension finishes that step.
This proves the asserted description.

All these groups satisfy the Følner condition.
Finite groups use the whole group, and each finite list in an abelian group lies in a finitely generated abelian group where boxes in the free directions times the finite factor suffice.
Directed unions preserve the finite-list criterion.
For an extension take a finite right Følner set \(F\) in the quotient for the images of the listed elements \(t\), and lift its points to \(s_f\).
For \(f,f\bar t\in F\) write \(s_f t=k_{f,t}s_{f\bar t}\) with \(k_{f,t}\) in the kernel, here using \(\bar t\) for the quotient image.
Take a right Følner set \(E\) in the kernel for these finitely many labels.
Then \(\bigcup_{f\in F}E s_f\) has relative error for \(t\) at most the quotient error plus the maximum kernel error, by comparison in each coset.
This also makes the use of (5) valid at arbitrary cardinality.

We need two group facts about (2) when \(K\) is torsion-free.
Write
\[
  \Delta=K\cap C
        =\{k\in K:\text{the conjugacy class of }k\text{ in }K
                                                   \text{ is finite}\}.
\]
It is abelian by [the finite-index center argument of C399 v4](Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications).
Indeed every finitely generated subgroup of \(\Delta\) has center of finite index by intersecting the centralizers of its generators.
For a torsion-free group \(J\) whose center \(Z(J)\) has finite index \(k\), left multiplication on the free \(\mathbb C Z(J)\)-module \(\mathbb C J\) gives a determinant character with value \(z^k\) on \(z\in Z(J)\).
For \(a\in[J,J]\), the central element \(a^k\) lies in the kernel of this character, so \(a^{k^2}=1\).
Thus \(J\) is abelian.
An element \(g\in C\) centralizes a positive power of each \(k\in K\), since \(\langle k\rangle\cap C_K(g)\) has finite index in \(\langle k\rangle\).
For \(k\in\Delta\), the conjugate \(gkg^{-1}\) lies in \(\Delta\) as well, so torsion-freeness of this abelian subgroup gives \(gkg^{-1}=k\).
Thus \(\Delta\subseteq Z(C)\).

Also \(gkg^{-1}k^{-1}\in\Delta\) for every \(k\in K,\ g\in C\), by normality of both groups.
It follows that
\[
          C\longrightarrow\prod_{k\in K}\Delta,\qquad
                   g\longmapsto (gkg^{-1}k^{-1})_{k\in K}              \tag{7}
\]
is a homomorphism.
For \(g,h\in C\) its value at \(gh\) in coordinate \(k\) is the conjugate by \(g\) of the value at \(h\) times the value at \(g\), and \(g\) centralizes \(\Delta\).
Its kernel is exactly \(C_U(K)\).
This proves the quotient assertion.
If \(K\) has unique roots, the same positive-power argument works for every \(k\in K\), proving \(C=C_U(K)\).
In particular a torsion-free group of class at most two has unique roots.
Indeed \(x^m=y^m\) makes \([x,y]^m=[x^m,y]=1\) by centrality of the commutator, so \(x,y\) commute and \((xy^{-1})^m=1\).

We can already prove the restriction assertion (2) for torsion-free \(K\) of class at most two.
For any finite involution-closed list in \(A\), use (5) to obtain the products \(w(a_i|_C)\in A\).
Here \(C=C_U(K)\) commutes with \(K\).
Apply the class two case of (4) proved above to the list \(a_i|_C\) and to \(H=C\).
This gives (1) on the generated ring, and each test on \(A_C\) needs only one finite list.
We will use **only this case** of the restriction assertion in the induction.

We now prove (4) by induction on the stage of a quotient \(Q\) of \(L\) by a central subgroup \(Z\).
Thus \(L\) is torsion-free, \(Z\subseteq Z(L)\) and \(L/Z=Q\).
It suffices in the end to use \(Z=\{1\}\).
If \(Q\) is trivial, \(L\) is abelian and the class two calculation applies.
For a directed union use a single preceding group containing the image of the finite support of \(w\) and pass to its full preimage in \(L\).
Limit stages need no new argument.

Suppose \(K\) is the preimage in \(L\) of the preceding kernel of \(Q\), with \(L/K\) finite or abelian.
In (2) now use \(L\) as ambient group, so \(C\le L\), and set \(M=KC\).
The subgroup \(K\) is elementary amenable since \(Z\) is abelian and \(K/Z\) is in the preceding stage.
Left multiply \(w\) by a group element in \(L\) so its identity coefficient is nonzero modulo \(p\).
This preserves (4).
Apply (5) in \(L\) with the single input \(w\) and with \(b=w|_C\).
As \(H\) commutes with \(L\), the same integral combination applied to \(w y_i\) gives
\[
                w' y_i\in A,\qquad w'\in\mathbb ZM,\qquad
                                      \bar w'\ne0 .                   \tag{8}
\]
In fact \(w'\) is the multiplier from (5) times \(b\).
The extra condition in (5) is precisely what ensures survival of the reduction.
Translate \(w'\) on the left in \(M\) so its identity coefficient is nonzero modulo \(p\).

Here \(C\) is torsion-free, \(\Delta=K\cap C\subseteq Z(C)\) and \(C/\Delta\) embeds in \(L/K\).
If \(L/K\) is abelian, \(C\) has nilpotency class at most two.
If \(L/K\) is finite, then \(C\) is abelian by the same finite-index center argument.
In either case \(C\) is normal in \(MH\), since it is normal in \(L\) and commutes with \(H\).
Apply the already proved class two restriction to \(MH\), with ring \(A\cap\mathbb Q[MH]\), and with normal subgroup \(C\).
Its centralizer there is \(L_1 H\), where \(L_1=C_M(C)\).
This gives a ring satisfying (1) on \(L_1 H\) and containing
\[
               (w' y_i)|_{L_1 H}=(w'|_{L_1})y_i .
\]
Indeed \(H\subseteq L_1 H\) and \(M\cap (L_1 H)=L_1\) because \(M\cap H\) commutes with \(C\).
Thus no term outside the required cosets can contribute, even with overlapping supports.
The multiplier \(w'|_{L_1}\) still has nonzero reduction by the translation in (8).

Finally \(Z\le\Delta\) and \(L_1\cap C\) is central in \(L_1\).
We have
\[
                  L_1/(L_1\cap C)\ \le\ M/C
                       \ \cong\ K/\Delta ,
\]
where the displayed inclusion denotes the induced injection.
Indeed the maps are restriction of \(M\rightarrow M/C\) to \(L_1\) with kernel \(L_1\cap C\), and restriction to \(K\) with kernel \(\Delta\) and image \(M/C\).
The right side is a quotient of \(K/Z\), so the left side belongs to the preceding stage by its subgroup and quotient closure.
Apply the induction hypothesis with multiplier group \(L_1\), central kernel \(L_1\cap C\), the new ambient ring and the unchanged list \(y_i\).
This proves (4).

### Passing to the subgroup in (2) and excluding denominators

For arbitrary torsion-free elementary amenable \(K\trianglelefteq U\), a matrix over \(A_C\) only uses the restrictions of a finite involution-closed list \(a_i\in A\) and finitely many group elements of \(C\).
Include those group elements as the auxiliary set in (5).
Let \(H\le C\) be generated by them and the supports of the restrictions.
The finite-index subgroup \(L\le K\) obtained in (5) commutes with \(H\).
It is torsion-free elementary amenable, and \(w(a_i|_C)\in A\) for all \(i\).
Apply (4) to these restrictions as elements of \(\mathbb Z[1/p]H\).
This proves (1) for the original matrix by trace preservation, hence gives the full assertion for \(A_C\).

For (3), a nonintegral element after multiplication by a suitable power of \(p\) would give \(w/p\in A\) with \(w\in\mathbb ZL\setminus p\mathbb ZL\).
Use \(H=\{1\}\) and \(y_1=1/p\) in (4).
The resulting bound on the scalar \(1/p\) contradicts \(\log(1/p)<0\).

### A second restriction from an action by homeomorphisms

Use \(U,X,H,B\) from the statement.
The group \(H\) commutes with \(B\) because both are normal and their intersection is trivial by faithfulness on \(B\).

First the orders in the rigid stabilizer of a prescribed nonempty open set have no finite upper bound.
Compare the argument for rigid level stabilizers on rooted trees in [Fernández-Alcober, Noce and Tracey, arXiv:1910.07296v1, Lemma 3.2 and Proposition 3.3, printed pp. 12–13](../literature/pdf/FNT20--author.pdf#page=13).
Here is a proof for the stated action.
If a finite bound existed, take a nonempty open set with the smallest possible finite maximum \(m\).
Every nonempty open subset of it has the same maximum.
In its rigid stabilizer choose a nontrivial element and take a power \(t\) of prime order \(q\).
A moved point has orbit length \(q\), so there is a nonempty open neighborhood \(V\) of that point with the \(q\) sets \(t^j V\) disjoint and contained in the chosen open set.
Choose \(u\in\operatorname{Rist}_B(V)\) of order \(m\).
The element \(tu\) cyclically permutes the \(q\) sets, and \((tu)^q\) is the product of the \(q\) conjugates of \(u\) by powers of \(t\).
Each conjugate moves points only in its own set.
Thus \((tu)^q\) has order \(m\) by faithfulness, while \(q\) divides the order of \(tu\) by the permutation of the sets.
It follows that \(tu\) has order \(qm\), impossible.

Fix a finite involution-closed list of elements \(a_i\in A\).
Represent by \(g_1,\ldots,g_s\) the distinct nonidentity cosets in \(U/H\) meeting their supports.
If the list of such cosets is empty, the restricted elements already lie in \(A\).
Otherwise for each \(j\) choose a nonempty open \(V_j\) such that the \(2s\) sets \(V_j,g_j V_j\) are pairwise disjoint.
Indeed there are no isolated points, since the local condition would require a nontrivial permutation supported at one point.
The open moved set of each \(g_j\) is therefore infinite.
Choose moved points successively so that all points and their indicated images are distinct by avoiding finitely many points and preimages.
Separate the finite set of points by disjoint neighborhoods and shrink the source neighborhoods to ensure the image conditions.

Choose \(t_j\in\operatorname{Rist}_B(V_j)\), of order \(q_j\) as large as desired or infinite.
Put \(v_j=g_j t_j g_j^{-1}\in B\).
All \(t_j,v_j\) commute and their cyclic groups form an internal direct product because each element moves points only in its own set and \(B\) acts faithfully.
The commuting maps
\[
                        x\longmapsto x t_j-v_j x
\]
preserve \(A\) additively and the \(j\)-th kills every label in \(g_j H\).
Their product sends \(a_i\) to \(w(a_i|_H)\), where \(w=\prod_j(t_j-v_j)\).
For a matrix \(Y\) over the ring generated by \(\mathbb ZH\) and this list of restrictions, put \(T=Y^*Y\).
Choose \(d\ge1\) independently of the orders, bounding the number of listed factors in any one monomial of fixed expressions for the entries of \(T\).
Then \(w^d T\) is over \(A\) exactly as in (6).

Write \(u=\operatorname{rk}_B(w)>0\).
The subgroup generated by the \(t_j,v_j\) and \(H\) is a direct product with \(H\), since \(B\) commutes with \(H\) and \(B\cap H=\{1\}\).
The cyclic calculation of [C602 (7)](Yin_C_A0602_v1.md#the-singular-comparison) gives
\[
    \frac{\mathcal P_B(w)}{u}
                   =\sum_{j:q_j<\infty}\frac{\log q_j}{q_j-1}.
\]
Indeed each difference has a unitary factor and a factor \(1-z_j\) with \(z_j\) of order \(q_j\).
For \(q_j<\infty\) the rank and logarithm are \(1-1/q_j\) and \((\log q_j)/q_j\).
At infinite order they are one and zero.
The joint trace is the product trace and zeros are omitted.
This gives the displayed formula by integrating the sum of the logarithms over the set where every factor is nonzero.
Consequently
\[
       0\le \mathcal P_U(w^d T)
             =u\mathcal P_H(T)+d\operatorname{rk}_H(T)\mathcal P_B(w).
\]
Divide by \(u\) and let the lower bound on the \(q_j\)'s tend to infinity.
This proves (1) for \(H,A_H\).
When \(H=\{1\}\), translating and restricting a nonintegral coefficient and subtracting an integer would give a scalar in \((0,1)\) with nonnegative logarithm.
Therefore \(A=\mathbb ZU\) in that case.

### Evaluation and scope

Take \(D(G)\), and let \(A\) at \(U=G\) or \(U=S\) be the ring from [C604 (1)](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups).
For every \(x\) in the kernel of the rational evaluation homomorphism of [C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse), every \(t\in G\) and any integral group polynomial \(h\) lifting \(t^{-1}x\) modulo \(p^j\), one has \(p^{-j}h|_U\in A\).
This assertion and (1) pass down each of the restrictions just proved and the [restriction in C638](Yin_C_A0638_v1.md#statement).
At an intersection of a descending chain take the ring generated by the restrictions of the original ring.
Any matrix test uses finitely many terms and hence agrees with the corresponding test at some earlier stage, as in [C638](Yin_C_A0638_v1.md#evaluation-on-a-descending-chain).

At a torsion-free elementary amenable endpoint (3) implies \(x_t\equiv0\bmod p^j\) for every \(j\), so every \(x_t=0\).
In particular if \(K\) and \(C_U(K)\) are torsion-free elementary amenable as stated above, (7) makes \(C\) itself torsion-free elementary amenable.
Thus (2) with this endpoint suffices.
The faithful action criterion gives the same conclusion by reaching the trivial subgroup.
For the reverse zero test and for invertibility of the pivots we use C587.
For a one-sided inverse modulo \(p\) with lifts \(X,Y\) satisfying \(XY\equiv I\bmod p\), the matrix \(I-Y(XY)^{-1}X\) vanishes in the affiliated algebra by finiteness.
Entrywise injectivity gives vanishing in the completion and reduction gives \(YX\equiv I\bmod p\).
Applying this for every prime gives \(\mathrm{SF}_+(G)\).

The arbitrary group case is unresolved.
In particular the large-rank calculation in (5) only selects a multiplier over an amenable subgroup.
Using its high powers directly would require sets whose size and boundary permit the estimate in (6).
The induction avoids that requirement for elementary amenable groups by passing to a smaller quotient at each successor step.
It does not provide such a passage for an arbitrary amenable simple group, or the initial Følner sets for a nonamenable group.

### Source comparisons

On 15 December 2026 UTC the search compared C638 and the abelian denominator count of [C473](Yin_C_A0473_v1.md#independent-translates-and-nilpotence) with literature on elementary amenable group rings, the determinant conjecture, arithmetic localization and rigid stabilizers.
The ordinary domain and rank results located in this search did not supply the denominator test for the intermediate ring in (1).
The terminology and order comparisons use the [published definitions in Le Boudec and Matte Bon](../literature/pdf/LBMB18.pdf#page=11) and the [author manuscript of Fernández-Alcober, Noce and Tracey](../literature/pdf/FNT20--author.pdf#page=13), respectively.
The inspected definitions, Lemma 3.2 and Proposition 3.3 concern these comparisons only.
No theorem of either paper is required in the determinant argument.

## Current assessment

[Selected decision](#decision-reviewed-multipliers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:47 |
| status | open |
| reason | The argument removes the multipliers by induction on a central quotient and treats the action case by disjoint rigid stabilizers. It awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Restrictions to the subgroup in (2) and to the kernel of an action, exclusion of denominators, the implication from (4), and the one-group consequences. |
| argument | [Argument](#argument) | Exact isolation (5), the class two bound, the elementary amenable induction, the rigid stabilizer calculation and evaluation on descending chains. |
| dependency | [C583](Yin_C_A0583_v1.md#decision-reviewed-coset-equations) | Domain in prime characteristic and injectivity in the regular representation for the finitely generated torsion-free nilpotent subgroup in (6). |
| dependency | [C604](Yin_C_A0604_v1.md#decision-reviewed-higher-precision) | Initial rings and divided lifts at every precision, before descent to subgroups. |
| dependency | [C638](Yin_C_A0638_v1.md#decision-reviewed-centralizer-restriction) | Locally finite steps in mixed descending chains. Its column and lattice calculations are adapted in (5) and (6). |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Pivot invertibility and the map from completed rational evaluations to affiliated evaluations. |
| dependency | [C602](Yin_C_A0602_v1.md#the-singular-comparison) | Only the cyclic rank and logarithm computation (7) for independent variables in an internal direct product. |
| support | [C399 v4](Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) | The finite-index center calculation used and reproduced before (7). |
| support | [C456](Yin_C_A0456_v1.md#ranks-over-an-elementary-amenable-quotient) | Comparison with the elementary amenable hierarchy in Linnell and Schick, Lemma 2.5. The induction stages used here are justified directly. |
| support | [Lettl and Sun, Theorem 1.1, p. 341](../literature/pdf/LS08.pdf#page=1) | Attribution for the coset covering lemma, proved here by the Følner condition in the needed case. |
| support | [Le Boudec and Matte Bon](../literature/pdf/LBMB18.pdf#page=11) | Section 2.1, p. 565, for rigid stabilizers and micro-supported actions, with the countability restriction removed from the definitions. |
| support | [Fernández-Alcober, Noce and Tracey](../literature/pdf/FNT20--author.pdf#page=13) | ArXiv v1, Lemma 3.2 and Proposition 3.3, for comparison with the unbounded orders in rigid level stabilizers on trees. |

### Decision reviewed-multipliers

| Field | Value |
| --- | --- |
| date | 2026-12-15T15:02 |
| status | proved |
| reason | The isolation works over finite Følner sets. The class two calculation and induction over central quotients remove the multiplier even for overlapping subgroups. The separate action criterion uses disjoint supports. Both give sufficient conditions for the single-group implications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Restrictions to the subgroup in (2) and to the kernel of an action, exclusion of denominators, the implication from (4), and the one-group consequences. |
| argument | [Argument](#argument) | Exact isolation (5), the class two bound, the elementary amenable induction, the rigid stabilizer calculation and evaluation on descending chains. |
| dependency | [C583](Yin_C_A0583_v1.md#decision-reviewed-coset-equations) | Domain in prime characteristic and injectivity in the regular representation for the finitely generated torsion-free nilpotent subgroup in (6). |
| dependency | [C604](Yin_C_A0604_v1.md#decision-reviewed-higher-precision) | Initial rings and divided lifts at every precision, before descent to subgroups. |
| dependency | [C638](Yin_C_A0638_v1.md#decision-reviewed-centralizer-restriction) | Locally finite steps in mixed descending chains. Its column and lattice calculations are adapted in (5) and (6). |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Pivot invertibility and the map from completed rational evaluations to affiliated evaluations. |
| dependency | [C602](Yin_C_A0602_v1.md#the-singular-comparison) | Only the cyclic rank and logarithm computation (7) for independent variables in an internal direct product. |
| support | [C399 v4](Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) | The finite-index center calculation used and reproduced before (7). |
| support | [C456](Yin_C_A0456_v1.md#ranks-over-an-elementary-amenable-quotient) | Comparison with the elementary amenable hierarchy in Linnell and Schick, Lemma 2.5. The induction stages used here are justified directly. |
| support | [Lettl and Sun, Theorem 1.1, p. 341](../literature/pdf/LS08.pdf#page=1) | Attribution for the coset covering lemma, proved here by the Følner condition in the needed case. |
| support | [Le Boudec and Matte Bon](../literature/pdf/LBMB18.pdf#page=11) | Section 2.1, p. 565, for rigid stabilizers and micro-supported actions, with the countability restriction removed from the definitions. |
| support | [Fernández-Alcober, Noce and Tracey](../literature/pdf/FNT20--author.pdf#page=13) | ArXiv v1, Lemma 3.2 and Proposition 3.3, for comparison with the unbounded orders in rigid level stabilizers on trees. |
| support | [DG21, §1](../literature/pdf/DG21--arxiv-v2.pdf#page=1) | Schur's theorem for groups with center of finite index. The needed torsion-free case is proved by the determinant character above. |
| support | [BHV08, G.2.1–2.2](../literature/pdf/BHV08--draft-2007.pdf#page=456) | Amenability of abelian groups and permanence under extensions and directed unions. |
| support | [BHV08, G.5.1](../literature/pdf/BHV08--draft-2007.pdf#page=472) | Følner criterion, using inversion for the right translates. |
| support | [BHV08, p. 470](../literature/pdf/BHV08--draft-2007.pdf#page=476) | Polynomial growth of finitely generated nilpotent groups, counted directly here for class at most two. |
| support | [Hungerford, II, Theorem 2.1](../literature/pdf/Hun74.pdf#page=102) | Finitely generated abelian decomposition. |
| review | [R597](../audits/reviews/Yin_R_A0597_v1.md#finding) | Independent review of all the assertions, group actions, singular logarithms, descent and five direct dependencies. |
