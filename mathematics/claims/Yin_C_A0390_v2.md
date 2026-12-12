---
author: Yin
---

# Repeated products and conjugate pairs in Gardam's group

## Statement

Let \(\Gamma\) be the seven-triangle group of [C108](Yin_C_A0108_v1.md#statement).
For a finite nonempty subset \(S\) of a group, an ordered representation of \(g\) in \(S^2\) means a pair \((s,t)\in S\times S\) with \(st=g\).

1. All nontrivial element centralizers in \(\Gamma\) are abelian and malnormal.
   Every \(S\subset\Gamma\) with \(1\le |S|\le4\) has an element whose square has just its diagonal representation.
   For an arbitrary list of product equalities between labels in \(\Gamma\), the two [linear necessary conditions](#a-linear-obstruction-for-any-finite-list-of-product-equalities) below hold.
   Unique nonzero powers and abelian centralizers alone do not imply the four-element assertion in a general torsion-free group.
2. There is a constructively specified \(476\)-element \(S\subset\Gamma\) with the following simultaneous properties.
   Every element has a distinct conjugate in \(S\) and every product in \(S^2\) has at least two ordered representations.
   Each proper nonempty subset has a uniquely represented product in its own square.
   There are nonzero integer coefficients on all of \(S\) summing to zero on every conjugacy class.
   Nevertheless, over every field every nonzero element supported in \(S\) has nonzero square.
3. For any finite nonempty \(A,B\) in any nonabelian torsion-free group with abelian malnormal centralizers of nonidentity elements, there is a \(t\) satisfying both injections (1) below.
   For such a choice, existence of a nonzero square-zero element supported in \(BtA\) is equivalent over the same field to existence of a zero product with nonzero factors supported in \(A\) and \(B\), in that order.

This answers the [support question](../ledger/Yin_L_A0092_v1.md#a-falsifiable-group-basis-interface-before-further-family-solving) in the actual group and limits the information obtainable from repeated products.
It neither asserts minimal cardinality of the example among all such sets nor decides the domain question.

## Argument

### From two sets to one support

Let \(A,B\) be finite nonempty subsets of a group \(G\).
Call \(t\in G\) suitable for the following construction if both maps
\[
  (b,a)\longmapsto bta,\qquad
  (b,k,a)\longmapsto btkta
  \quad(b\in B,\ k\in AB,\ a\in A)
  \tag{1}
\]
are injective on the indicated Cartesian products.
Here \(AB\) is the set of collected group elements, so the second map does not separate different factorizations of a single \(k\).
The existence proof below gives such a \(t\) in \(\Gamma\) for every \(A,B\).

Write \(S=BtA\) and \(s_{ba}=bta\).
Suppose each element of \(AB\) has at least two representations.
For \(a\in A,\ b\in B\) choose a different pair \((a',b')\) with \(ab=a'b'\).
Cancellation gives \(a'\ne a,\ b'\ne b\).
Then
\[
 s_{b'a'}=(b'b^{-1})\,s_{ba}\,(b'b^{-1})^{-1},
 \qquad
 s_{ba}^2=s_{ba'}s_{b'a}.
 \tag{2}
\]
The conjugate mate is distinct by the first injection.
More generally, replacing the middle product \(ac\) in \(s_{ba}s_{cd}=bt(ac)td\) by an alternative representation gives a different ordered pair for every product.
Thus the mate and repeated-square conclusions require only the first injection in (1).
For every \(k\in AB\) all labels \(s_{ba}\) with \(ab=k\) are conjugate by (2).
In a block of size \(m\ge2\), assign \(m-1\) coefficients equal to 1 and the last equal to \(-(m-1)\).
This gives a full-support integral element with zero coefficient sum in every conjugacy class, even if some of these blocks merge under conjugacy.

The second injection gives the precise converse about unique representations.
For \(R\subseteq S\) put \(A_b=\{a:s_{ba}\in R\}\) and \(B_d=\{c:s_{cd}\in R\}\).
Representations of \(btk t d\) in \(R^2\) are in bijection with representations of \(k\) in \(A_bB_d\), since both outer indices and the middle product are forced.
Consequently, if every proper nonempty subrectangle of \(A\times B\) contains a uniquely represented product relative to that subrectangle, then every nonempty \(R\subseteq S\) whose square has no uniquely represented product must be all of \(S\).
Indeed each nonempty \(A_b\) and each nonempty \(B_d\) then give \(A_b=A,\ B_d=B\).
At least one such row exists and meets every column, so all the columns are full.

### The exact coefficient equations

Over any field \(F\) let
\[
 D=\sum_{b\in B,\ a\in A}m_{ba}s_{ba},\qquad
 \alpha_b=\sum_{a\in A}m_{ba}a,\qquad
 \beta_d=\sum_{c\in B}m_{cd}c \quad(d\in A).
\]
Using both injections in (1), the coefficient at \(btk t d\) in \(D^2\) is
\[
       \sum_{\substack{a\in A,\ c\in B\\ ac=k}}m_{ba}m_{cd}
             =(\alpha_b\beta_d)_k.
 \tag{3}
\]
These exhaust the coefficients.
Thus \(D^2=0\) holds exactly when every row element \(\alpha_b\) annihilates every column element \(\beta_d\).
If \(D\ne0\), some row and some column are nonzero.
Conversely, given \(0\ne\alpha\in F[A]\), \(0\ne\beta\in F[B]\) with \(\alpha\beta=0\), put \(m_{ba}=\beta_b\alpha_a\).
Then \(D=\beta t\alpha\ne0\) by the first injection, and \(D^2=0\).
Here \(F[A]\) and \(F[B]\) denote the indicated linear spans.
In particular, every nonzero square-zero solution on \(S\) gives one with coefficient matrix of rank one supported within \(S\), though this operation need not preserve its exact nonzero coordinates.

The two-set problem on arbitrary \(A,B\) is therefore equivalent, in groups admitting (1) for every such pair, to testing squares just on supports of the form (1).
This keeps the group and the field fixed, as in the [same-group square-zero reduction](Yin_C_A0095_v1.md#from-a-single-element-back-to-a-domain).
It gives no smaller support bound for the original domain question.

### Separating the two occurrences of the same element

Let \(G\) be nonabelian and torsion-free with every nonidentity centralizer abelian and malnormal.
Malnormality of \(M\) means \(M\cap gMg^{-1}=\{1\}\) for \(g\notin M\).
In particular, commuting nonidentity elements have the same centralizer, \(C_G(u^j)=C_G(u)\) for \(u\ne1,\ j\ne0\), and every nonzero power map is injective.
For the first assertion each centralizer is contained in the other by abelianness.
The second follows from the first and torsion-freeness.
The last follows by putting two equal-power roots in the common abelian centralizer of their nontrivial power, or directly from torsion-freeness when that power is trivial.
No nonidentity element \(u\) is conjugate to its inverse, since such a conjugator would belong to \(C_G(u)\) by malnormality and give \(u^2=1\).

Choose \(z\ne1\) commuting with none of the nonidentity elements of \(B^{-1}B\cup AA^{-1}\).
To see existence choose noncommuting \(r,s\).
The elements \(r^i s\), \(i\ge0\), are nonidentity and pairwise noncommuting.
Indeed, two commuting ones would both commute with their nontrivial quotient \(r^{i-j}\), hence with \(r\), forcing \(s\) to commute with \(r\).
Each forbidden abelian centralizer therefore removes at most one index.
This choice only needs abelian centralizers and torsion-freeness.

Put \(t=z^n\) for \(1\le n\le N\).
Each potential collision \(bz^na=b'z^na'\) of distinct pairs occurs for at most one \(n\).
Otherwise \(b'^{-1}b=z^n(a'a^{-1})z^{-n}\) at two indices, contradicting the choice of \(z\).
The same reasoning shows that the first injection alone holds for all sufficiently large \(n\) without the malnormality hypothesis.

For a fixed pair of distinct triples, a collision in the second map is equivalent to
\[
 z^{-n} X z^n = U w_n V,\qquad
 X=b'^{-1}b,\quad Y=a'a^{-1},\quad
 U=k',\quad V=k^{-1},\quad w_n=z^nYz^{-n}.
 \tag{4}
\]
This follows by rearranging \(bz^nkz^na=b'z^nk'z^na'\).
If \(X=Y=1\) a collision would force \(k=k'\).
If exactly one is trivial, there is at most one collision index by the same argument as for pairs.
Assume henceforth \(X,Y\ne1\), and let \(E\subseteq\{1,\ldots,N\}\) be the indices satisfying (4).

Fix \(h>0\), put \(Z=z^h\), and let \(E_h=\{n:n,n+h\in E\}\).
Comparing (4) at \(n\) and \(n+h\) gives
\[
 Z^{-1}U w_n VZ=UZ w_nZ^{-1}V,\qquad
 w_n (VZV^{-1}Z) w_n^{-1}=U^{-1}ZUZ.
 \tag{5}
\]
Here \(L=VZV^{-1}Z\ne1\), since \(Z\) is not conjugate to \(Z^{-1}\).
Thus for any \(n,m\in E_h\) one has \(w_n^{-1}w_m\in M=C_G(L)\).

A positive difference \(\ell\) cannot occur twice in \(E_h\).
Otherwise take \(n,n+\ell,m,m+\ell\in E_h\) with \(m>n\).
We would have
\[
  F=w_n^{-1}w_{n+\ell}\in M,\qquad
  z^{m-n}Fz^{-(m-n)}=w_m^{-1}w_{m+\ell}\in M.
\]
We have \(F\ne1\) because \(Y\) does not commute with \(z^\ell\).
Malnormality gives \(z^{m-n}\in M\) and hence \(M=C_G(z)\).
But then \(w_n^{-1}z^\ell w_n=Fz^\ell\in M\), so malnormality gives \(w_n\in M\) as well.
This contradicts \(Y\notin C_G(z)\).

It follows that \(\binom{|E_h|}{2}\le N-1\), whence
\[
 \binom{|E|}{2}
    =\sum_{h=1}^{N-1}|E_h|
    \le (N-1)(1+\sqrt{2N}).
\]
For each fixed pair of distinct triples there are \(O(N^{3/4})\) bad indices.
There are only finitely many pairs of triples and pairs of labels, so the proportion of indices failing (1) tends to zero.
This proves simultaneous existence using the same \(z^n\) at both positions, without assuming that arbitrary mixed words can be separated.

### The actual arithmetic group

For \(1\ne u\in\Gamma\), lift its faithful projective class to \(Z\in\mathcal D^\times\) in the [C108 model](Yin_C_A0108_v1.md#decision-skew-triangle-model).
By [C390](Yin_C_A0390_v1.md#noncentral-division-algebra-centralizers), \(K[Z]\) is a cubic field over \(K=\mathbb F_2(s)\), and the [projective centralizer](Yin_C_A0390_v1.md#projective-centralizers-of-actual-nonidentity-words) is \(K[Z]^\times/K^\times\).
If \(gug^{-1}\) commutes with \(u\), a lift of \(g\) conjugates \(Z\) into this field.
Its noncentral conjugate also generates a cubic field, necessarily the same one.
The lift therefore acts by a \(K\)-automorphism on \(K[Z]\), and a positive power acts trivially since there are at most three possible images of \(Z\).
Thus some \(g^j\) commutes with \(u\).
If \(g\ne1\), torsion-freeness and the abelian centralizer of \(g^j\) give \(gu=ug\).
Consequently all nontrivial centralizers are malnormal.
Indeed if \(1\ne v\in C_\Gamma(u)\) and \(gvg^{-1}\in C_\Gamma(u)\), the two commute and the preceding argument gives \(g\in C_\Gamma(v)=C_\Gamma(u)\).

The group is nonabelian.
The representatives \(X+c_a,X+c_b\) in [C108](Yin_C_A0108_v1.md#the-skew-division-ring-and-the-triangular-products) do not commute, since the two coefficients of \(X\) differ by \((c_a+c_b)^2+(c_a+c_b)\) and \(c_a+c_b=\theta^4+\theta^3=\theta^2+1\notin\mathbb F_2\).
Ordinary noncommutation here implies projective noncommutation by C390's projective scalar argument.

Take \(A=P\), \(B=Q\) exactly as in [C105 v3](Yin_C_A0105_v3.md#argument), including its indicated left translation.
This fixes all seventeen rows and twenty-eight columns.
For a completely specified choice of words, take \(r=a,\ s=b\), choose the first \(i\ge0\) for \(z=r^i s\) satisfying the finite noncommutation tests above, and take the first \(n\ge1\) for which (1) holds.
The [C105 v2 normalizer](Yin_C_A0105_v2.md#a-finite-complete-rewriting-system) decides every equality involved and the preceding proof guarantees termination.
For (2) choose the first alternative cell in the fixed row and column order.
This is a constructive description by terminating choices, with no numerical search or solver run asserted.

The nonunique products and minimality statement of C105 v3 give (2) and the proper-subset conclusion.
Its coefficient exclusion over every field and (3) rule out every nonzero square-zero combination on this support.
This disposes of universal deletion by conjugacy singletons and diagonal squares, even strengthened by testing all ordered products for unique representations.
A genuine zero divisor still requires simultaneous cancellation of the actual coefficients.

### What positive characteristic would supply

For any group \(H\), any field \(F\), and a genuine product \(0=\alpha\beta\) with both factors nonzero in \(F[H]\), their supports \(A,B\) have no uniquely represented product.
The construction applies inside \(H\) whenever (1) is available.
Without that hypothesis one can always use \(H*\langle t\rangle\) with \(t\) an infinite cyclic generator, since reduced words separate the indicated tuples in (1).
The case \(k=1\) leaves a syllable \(t^2\), distinct from the two separated \(t\)-syllables for \(k\ne1\), and trivial outside factors simply leave the corresponding end empty.
Torsion-freeness is preserved for torsion-free \(H\) by cyclic reduction, as in [C95](Yin_C_A0095_v1.md#from-a-single-element-back-to-a-domain).
This explains the obstruction supplied by any positive-characteristic counterexample without attributing such a counterexample to \(\Gamma\) or requiring any external positive-characteristic theorem.
The same nonzero square-zero combination need not lift to characteristic zero.
The integral class balances supplied by (2) alone are only linear constraints.
A complex zero-product pair would imply a nonintegral scalar regular kernel dimension as in the [Task relation](../tasks/Yin_T_A0002_v1.md#relation-to-the-atiyah-task), but the support construction by itself gives no such pair.

### A linear obstruction for any finite list of product equalities

Suppose \(s_0,\ldots,s_{q-1}\in\Gamma\) are not all equal.
Fix any list of actual equalities \(s_i s_j=s_k s_l\), including as many of the ordered product fibers as desired.
For a field \(F\) and a scalar \(\lambda\in F^\times\), consider the simultaneous equations
\[
        x_i+\lambda x_j=x_k+\lambda x_l,\qquad x\in F^q .
        \tag{6}
\]
For each of \(r=7,3\) one of the following must hold.

* There is a nonconstant solution of (6) with \(F=\mathbb F_r,\ \lambda=1\).
* There is a nonconstant solution in characteristic two for some \(\lambda^r=1\).
  The field can be taken to be \(\mathbb F_8\) for \(r=7\) and \(\mathbb F_4\) for \(r=3\).

More precisely, the first possibility is provided by the corresponding character \(\psi\) or \(d\) of [C108](Yin_C_A0108_v1.md#statement) when that character varies on the labels.
The second is necessary when the character is constant.
When the constant value is zero one can take \(\lambda=1\) and \(F=\mathbb F_2\) in the second possibility.
These tests concern the group labels and do not use proposed group-algebra coefficients.

For \(r=7\) suppose all \(\psi(s_i)\) coincide.
In the [skew series model at zero](Yin_C_A0383_v1.md#the-actual-faithful-model-and-torsion-freeness), word representatives \(f_i\) are units of \(E[[X;\sigma]]\) with \(E=\mathbb F_8\), \(\sigma(c)=c^2\), \(Xc=\sigma(c)X\).
Their constant terms are the same \(\kappa=\theta^{3\psi(s_i)}\) by the [letter formulas](Yin_C_A0108_v1.md#statement).
Put \(h=f_0\).
The series \(f_i h^{-1}\) all have constant term 1.
At least one is noncentral, since a series in \(\mathbb F_2[[X^3]]\) would commute with \(\mathcal D\) and hence, for an element of \(\mathcal D\), belong to its center \(K\).

Choose the first positive degree \(m\) at which some coefficient of the series \(f_i h^{-1}\) is nonzero if \(3\nmid m\), or outside \(\mathbb F_2\) if \(3\mid m\).
For each \(i\) divide \(f_i\) by the truncation of \(f_i h^{-1}\) in degrees strictly below \(m\).
This is a central polynomial in \(X^3\) with constant term 1, so it leaves the projective class unchanged.
After the division,
\[
 f_i h^{-1}=1+u_i X^m+O(X^{m+1}),\qquad u_0=0.
\]
Here the error denotes terms of degree at least \(m+1\).
The coefficient at degree \(m\) in \(f_i f_j h^{-2}=(f_i h^{-1})h(f_j h^{-1})h^{-1}\) is
\[
                   u_i+\lambda u_j,\qquad
                   \lambda=\kappa/\sigma^m(\kappa).
\]
If \(s_i s_j=s_k s_l\), the two normalized products differ by a central scalar series whose terms below degree \(m\) equal those of 1.
For \(3\nmid m\) its degree-\(m\) coefficient is zero, giving (6) with the nonconstant vector \(u\).
For \(3\mid m\) we have \(\lambda=1\) and (6) holds in the additive space \(E/\mathbb F_2\).
A binary linear functional detecting a nonzero class gives a nonconstant binary solution.
Likewise if \(\kappa=1\), projection to a binary coordinate suffices in the first case.

For \(r=3\) use the [faithful semidirect product at infinity](Yin_C_A0108_v1.md#explicit-separating-quotients) with \(T=X^{-1}\).
If the types are equal, the images \(s_i s_0^{-1}\) there belong to \(U_1\).
In the first layer \(U_m/U_{m+1}\) where they differ, let \(u_i\in E\) denote their coordinates, with \(u_0=0\).
Conjugation by \(s_0\) acts by \(L=\sigma^{d(s_0)}\), since the unit series part acts trivially on that layer and the cyclic generator acts by conjugation by \(X\).
Consequently \(u_i+Lu_j=u_k+Lu_l\) in the additive binary space \(E\).
Since \(L^3=I\) and \(t^3-1\) splits with simple roots over \(\mathbb F_4\), extend scalars from \(\mathbb F_2\) to \(\mathbb F_4\) and take a nonconstant coordinate in an eigenbasis.
This gives (6) at the corresponding eigenvalue.
When \(d(s_0)=0\), \(L=I\) and a binary coordinate suffices.

### Four distinct labels in the actual group

In every set of four distinct elements of \(\Gamma\), at least one square has just its diagonal representation.
No assumption on conjugate mates is needed.
Together with [C390 for at most three labels](Yin_C_A0390_v1.md#no-diagonal-collision-certificate-on-at-most-three-labels), successive deletion by this test alone therefore empties every set of at most four labels.

Suppose otherwise and choose one alternative product for each square.
By cancellation and uniqueness of square roots its two factors must be distinct and different from the squared label.
Assign to each label the one other label omitted from its chosen product.
This assignment has no fixed points.

If two labels \(a,b\) omit the same \(d\), call the remaining label \(c\).
By inverting all four labels and reversing the products if necessary we have \(a^2=bc\).
If \(b^2=ca\), then \(a^3=bca=b^3\), impossible by unique cube roots.
If \(b^2=ac\), put \(x=ab^{-1}\ne1\).
Then \(b^2=xa^2=x^2 b x b\), so \(bxb^{-1}=x^{-2}\), contrary to [C383's separation of powers](Yin_C_A0383_v1.md#distinct-positive-and-negative-powers).
Thus the omission assignment is a permutation.

If it consists of two transpositions, name the two pairs \(a,b\) and \(c,d\) with \(a^2=cd\).
The squares of \(c,d\) are \(ab,ba\) in some order by unique square roots.
If \(c^2=ab\) and \(d^2=ba\), then \(d=a^{-1}ca\) by uniqueness, so \(a^2=ca^{-1}ca\).
This gives \((ca^{-1})^2=1\), contradicting distinctness.
If \(c^2=ba\) and \(d^2=ab\), then \(c=a^{-1}da\) and \(a^2=a^{-1}dad\).
Thus \((ad)^2=a^4\), again contradicting uniqueness of square roots and distinctness.

The remaining permutation is a four-cycle.
Number the labels modulo four so that \(s_i\) omits \(s_{i+1}\).
Let \(\epsilon_i=1\) when \(s_i^2=s_{i+2}s_{i+3}\) and \(\epsilon_i=-1\) when the order is reversed.
An additive solution \(y\) of \(2y_i=y_{i+2}+y_{i+3}\) in \(\mathbb F_7\) must be constant.
Indeed subtract \(y_0\) throughout.
Then \(y_3=2y_1,\ y_2=-2y_1,\ 2y_2=y_1\), so \(5y_1=0\).

The \(r=7\) test above now gives a nonconstant \(x\) in \(\mathbb F_8\) and \(\lambda\in\mathbb F_8^\times\) with
\[
  e_i:=x_i+x_{i+2}=\lambda^{\epsilon_i}d_i,\qquad
  d_i:=x_i+x_{i-1}.
\]
Indeed the reversed product exchanges the two indices on the right of (6), replacing \(\lambda\) by its inverse in this expression.
As \(e_i=d_i+d_{i-1}\), we have \(d_{i-1}=(1+\lambda^{\epsilon_i})d_i\).
If one \(d_i\) vanished, all would vanish by this recursion, against nonconstancy.
Using \(e_{i+2}=e_i\) gives
\[
 (1+\lambda^{\epsilon_i})(1+\lambda^{\epsilon_{i-1}})
        =d_{i+2}/d_i=\lambda^{\epsilon_i-\epsilon_{i+2}} .
 \tag{7}
\]
If \(\epsilon_{i-1}=\epsilon_i\), the left side is \(1+\lambda^{2\epsilon_i}\), whereas the right side is either 1 or \(\lambda^{2\epsilon_i}\).
Both are impossible in characteristic two.
The signs must therefore alternate.
Then (7) gives \(\lambda+\lambda^{-1}=1\), making \(\lambda\) an element of order three in the multiplicative group of order seven.
This last contradiction completes the exclusion.

### Why unique roots and abelian centralizers do not suffice for four labels

Let \(u=\mathrm i\), \(\lambda=-1+u\), \(R=\mathbb Z[\mathrm i,1/2]\), and use
\[
 G=R\rtimes\mathbb Z,\qquad
 (v,m)(w,n)=(v+\lambda^m w,m+n).
\]
Multiplication by \(\lambda\) preserves the additive group \(R\) bijectively since \(\lambda^{-1}=(-1-u)/2\).
The group is torsion-free by projection to \(\mathbb Z\) and then torsion-freeness of \(R\).
A nonzero translation has exactly the translations as centralizer since \(|\lambda|\ne1\).
For \((v,m)\) with \(m\ne0\), a commuting pair \((w,n)\) must satisfy \((1-\lambda^m)w=(1-\lambda^n)v\).
Thus the projection of this centralizer to \(\mathbb Z\) is injective.
All nontrivial centralizers are abelian and all nonzero powers have unique roots in the sense of injectivity.

Put \(s_j=((1-\lambda)u^j,1)\), with indices modulo four.
These are four distinct conjugates of \((0,1)\), by translations \((u^j,0)\).
The identity \(1+\lambda=-1-\lambda u\) gives \(s_j^2=s_{j+2}s_{j+3}\) for all \(j\).
Consequently the four labels admit both the actual conjugate mates and the repeated squares of (2) in the sense required by L92.
They still give no zero divisor over any field.
Indeed finite supports in the additive group \(R\) have a unique maximal element under the lexicographic order of real and imaginary parts, so the top term proves its group algebra is a domain.
For the semidirect product, the highest integer degree in a product of two nonzero elements has coefficient the product of the first top coefficient and an automorphic image of the second, again nonzero.
This example concerns conjugacy in the displayed ambient group, without assuming that every conjugator is generated by the four labels.
Its translation centralizer is normal and hence fails the malnormality used in the two-occurrence separation argument.


## Assessment history

### Decision square-supports

| Field | Value |
| --- | --- |
| date | 2026-12-12T18:48 |
| status | open |
| reason | The four-label theorem and the construction of a larger support passing all the stated combinatorial tests await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two linear tests, group structure, four-label theorem and its boundary, simultaneous 476-label properties and general two-set equivalence. |
| argument | [Argument](#argument) | Equalities (1)–(7), malnormality and the construction of a common translating element, arithmetic model, finite field tests, four-label cases and the counterexample. |
| dependency | [Centralizers and roots](Yin_C_A0390_v1.md#decision-reviewed-roots-and-collisions) | Ordinary and projective centralizers, unique powers and diagonal exclusion through size three. |
| dependency | [Actual model](Yin_C_A0108_v1.md#decision-skew-triangle-model) | Faithful projective model, characters and generator values, skew multiplication and separating representation at infinity. |
| dependency | [Powers and torsion](Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching) | Expansion at zero, torsion-freeness and nonconjugacy of distinct powers. |
| dependency | [Actual rectangle](Yin_C_A0105_v3.md#decision-first-radius-sum) | The exact translated seventeen rows and twenty-eight columns, fiber multiplicities, proper-subrectangle property and coefficient exclusion over every field. |
| dependency | [Word equality](Yin_C_A0105_v2.md#a-finite-complete-rewriting-system) | Decision procedure for equality in the two-generator presentation, with the established identification of presentations. |

### Decision reviewed-square-supports

| Field | Value |
| --- | --- |
| date | 2026-12-12T18:57 |
| status | proved |
| reason | The common translate preserves the exact product fibers and coefficient obstruction, while the power and leading-term tests exclude all four-label exceptions. The new example rules out universal deletion by the two combinatorial tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two linear tests, group structure, four-label theorem and its boundary, simultaneous 476-label properties and general two-set equivalence. |
| argument | [Argument](#argument) | Equalities (1)–(7), malnormality and the construction of a common translating element, arithmetic model, finite field tests, four-label cases and the counterexample. |
| dependency | [Centralizers and roots](Yin_C_A0390_v1.md#decision-reviewed-roots-and-collisions) | Ordinary and projective centralizers, unique powers and diagonal exclusion through size three. |
| dependency | [Actual model](Yin_C_A0108_v1.md#decision-skew-triangle-model) | Faithful projective model, characters and generator values, skew multiplication and separating representation at infinity. |
| dependency | [Powers and torsion](Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching) | Expansion at zero, torsion-freeness and nonconjugacy of distinct powers. |
| dependency | [Actual rectangle](Yin_C_A0105_v3.md#decision-first-radius-sum) | The exact translated seventeen rows and twenty-eight columns, fiber multiplicities, proper-subrectangle property and coefficient exclusion over every field. |
| dependency | [Word equality](Yin_C_A0105_v2.md#a-finite-complete-rewriting-system) | Decision procedure for equality in the two-generator presentation, with the established identification of presentations. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0330_v2.md#whole-finding) | All three assertions, their inputs and boundaries, including the complete construction and the same-field equivalence. |

## Current assessment

[Selected decision](#decision-reviewed-square-supports)
