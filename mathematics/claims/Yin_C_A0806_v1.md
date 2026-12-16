---
author: Yin
---
# Affine covers and three character projections with elementary abelian finite subgroups

A researcher working on a delegated investigation for Yin on 16 December 2026 derived this argument for [A0005](../tasks/Yin_T_A0005_v1.md#contract).
It examines the zero product test in [C800](Yin_C_A0800_v1.md#statement) when every finite subgroup is an elementary abelian \(2\)-group.
The coefficient equations give an affine cover with signs.
Some obstructions come from dimensions alone, but four disjoint affine lines can pass those checks.
Conjugating the subgroup elements along the lines gives additional identities that exclude this configuration and complete the test at order eight.

## Statement

Let \(G\) be a group in which every finite subgroup is an elementary abelian \(2\)-group.
Let \(H,F,K\) be finite subgroups and suppose that \(f=|F|\) bounds the orders of all finite subgroups of \(G\).
In particular \(f=\ell(G)\).
Let \(P,Q,R\) be the character projections of \(H,F,K\) in \(\mathbb CG\), respectively, with
\[
             e_{L,\chi}=|L|^{-1}\sum_{s\in L}\chi(s)s,
             \qquad \chi:L\rightarrow\{1,-1\}
\]
for homomorphisms \(\chi_H,\chi_F,\chi_K\).
Assume \(PQ\ne0\) and \(QR\ne0\), equivalently that the characters agree on the adjacent intersections.

Use multiplicative notation in \(G\), including \(a^u=u^{-1}au\), and view its finite subgroups as vector spaces over \(\mathbb F_2\).
Write the quotient \(V=H/(H\cap F)\) additively.
For \(x\in V\) represented by \(h\in H\), set
\[
 A_x=C_F(h),\qquad
 D_x=\{u\in F:huk\in F\text{ for some }k\in K\}.
\]
For \(W\le V\) write \(A_W=\bigcap_{x\in W} A_x\) and \(r(W)=\operatorname{codim}_F A_W\).
Call \(W\) tight if \(r(W)=\dim W\).

1. Each nonempty \(D_x\) is a coset of \(A_x\).
   For \(u\in D_x\) choose \(k\) as above and put \(z=huku\).
   The sign \(\epsilon_x=\chi_H(h)\chi_K(k)\chi_F(z)\) is independent of these choices and of \(u\).
   Then
   \[
                PQR=0
          \quad\Longleftrightarrow\quad
                F=\bigcup_{\epsilon_x=-1} D_x .                    \tag{1}
   \]
   The union uses only labels with nonempty domain.
2. One has \(r(W)\ge\dim W\).
   If \(x\) belongs to the span of labels \(y_1,\ldots,y_m\), then \(A_x=\bigcap_{i=1}^m(A_x A_{y_i})\).
   A cover by the nonzero labels splits at any proper nonzero tight subspace in the sense of the [slicing argument](#slicing-at-a-tight-subspace).
   In particular \(PQR\ne0\) if \(V\) admits a complete flag of tight subspaces or if \(\dim V\le2\).
   The same conclusions hold with \(H,K\) interchanged.
3. Suppose four nonempty domains are inverse images of disjoint affine lines of distinct directions under the same quotient map from \(F\) to a three-dimensional space.
   This is impossible, even without conditions on the four signs.
4. If \(f=8\), then \(PQR\ne0\).

The last conclusion uses the hypothesis on **all** finite subgroups of \(G\).
It leaves open the three-projection test for other types of finite subgroups at order eight and the general rank assertion of A0005.

## The matching equations

Whenever two involutions in \(G\) have a product of finite order they commute.
Indeed their subgroup is finite, since each word is a power of the product or such a power times one generator.
We also use this observation when one generator is the identity.
In particular, for an involution \(a\) and \(u\in F\),
\[
                   [a,a^u]=1\quad\Longrightarrow\quad [a,u]=1,       \tag{2}
\]
because \((au)^4=1\).

Multiplying \(h\) by an element of \(H\cap F\) does not change \(A_x\) or \(D_x\).
The intersection of any \(F\)-double coset with \(H\), if nonempty, is a single coset of \(H\cap F\).
In fact if \(h'=a h b\in H\) with \(a,b\in F\), then \(h'=h^a ab\).
The square of \(h'\) shows that \(ab\) commutes with \(h^a\) and hence with \(h\).
Since \(h'\) commutes with \(h\), so does \(h^a\), and (2) gives \(h'=h ab\).
The same holds for \(K\).

A match \(huk\in F\) is equivalent to
\[
                           k^u=h z,\qquad z\in F .                 \tag{3}
\]
Here \(z\) commutes with \(h\) since \(hz\) is an involution or the identity.
It commutes also with \(k\), and \(C_F(k)=C_F(h)\).
By the double coset property the class of \(k\) modulo \(K\cap F\) is unique for a given matched \(x\).
The correspondence between matched classes on the two sides is bijective, with identical domains, by inversion of \(huk\).
At a second match \(u'\) we may therefore use the same \(h,k\).
Equation (3) gives \(h^{uu'}=hzz'\) commuting with \(h\), whence \(uu'\in A_x\) by (2) and \(z=z'\).
Conversely every translate of \(u\) by \(A_x\) works.
Changing either representative multiplies \(z\) by the same element of the adjacent intersection.
The sign is unchanged by character agreement.
In particular \(D_0=A_0=F\) and \(\epsilon_0=1\).

For completeness, in a product of two character projections the coefficient at the identity is proportional to the sum of their character product over their intersection.
This sum is zero for different restrictions by translating by an element where they differ, and is the intersection order otherwise.
Translation by the two subgroups recovers the remaining coefficients on the support, proving the adjacent test.
Likewise for \(u\in F\) the coefficient of \(PQR\) at \(u\) is
\[
         \frac{|H\cap F|\,|K\cap F|}{|H|\, f\, |K|}\,
             \chi_F(u)\sum_{x:\ u\in D_x}\epsilon_x,               \tag{4}
\]
since the middle element in a contributing factorization is \(huk=zu\).
All other coefficients on \(HFK\) follow by left and right translation with character factors.

## Products of matches

We prove the following implication, including for two different points of \(F\).
\[
 \left.
 \begin{aligned}
   &u\in D_x,\quad v\in D_y,\\
   &uv\in A_{x+y}
 \end{aligned}\right\}
 \quad\Longrightarrow\quad
 u,v\in D_x\cap D_y\cap D_{x+y},
 \qquad \epsilon_{x+y}=\epsilon_x\epsilon_y .                      \tag{5}
\]
Represent \(x,y\) by \(X,XY\) with \(X,Y\in H\), and write \(g=uv\).
Then \([g,Y]=1\).
By (3) the group \(K^u\) contains the commuting involutions or identities
\[
                     Xd,\qquad (XY)^g d',
             \qquad d\in C_F(X),\quad d'\in C_F(XY).
\]
Expanding commutativity and cancelling \(dd'\) on the right gives
\[
                X X^g Y^d=X^g Y X^{d'}=X^g X Y^{d'},
\]
where \(X^{d'}=XY Y^{d'}\).
Thus \((X X^g)^2=Y^{d'} Y^d\).
Conjugation by \(g\) inverts the left side and fixes the right side.
Consequently \((Xg)^8=1\) and \(g\) commutes with \(X\), hence with \(XY\).
Both matches hold at both points.

Moreover \(d\) centralizes \(X^{d'}=X Y Y^{d'}\), and the last displayed equality gives \(Y^{d'}=Y^d\).
Thus \(d\) both fixes and inverts \(Y Y^d\).
By (2) it commutes with \(Y\), as does \(d'\).
Both shifts \(d,d'\) therefore commute with both representatives.
Multiplying the two matches at the same point now gives the product match with shift \(dd'\) and the asserted sign.
In particular at each point the matching labels form a subspace and the signs form a character there.
Their sum vanishes exactly when some sign there is negative.
This proves (1) by (4).

## Slicing at a tight subspace

For the inverse image \(\widetilde W\) of \(W\) in \(H\), the subgroup \(\widetilde W A_W\) is finite because its factors commute.
Their intersection is \(H\cap F\), so its order \(2^{\dim W}|A_W|\) is at most \(f\).
This proves the rank inequality.

For the further intersection formula in part 2, let \(h,h_i\) represent \(x,y_i\).
If \(u\in A_x A_{y_i}\), then \(h^u\) commutes with \(h_i\).
Indeed one can discard the factor in \(A_x\) and conjugate the commuting pair \(h,h_i\) by the factor in \(A_{y_i}\).
If this holds for all \(i\), then \(h^u\) commutes with \(h\), since \(h\) is a product of some \(h_i\) and an element of \(H\cap F\), and that intersection centralizes \(h^u\).
Now (2) gives \(u\in A_x\), proving the nontrivial inclusion.

For this reduction we only need the following data on two finite binary vector spaces \(V,F\), with \(F\) still written multiplicatively.
We have \(A_0=D_0=F\), subspaces \(A_x\), domains \(D_x\) that are empty or cosets of \(A_x\), the rank inequality, \(A_x\cap A_y\le A_{x+y}\), and (5) without the sign conclusion.
The intersection inclusion follows in our case by centralizing both factors.
The reduced data need not arise from subgroups of a new group.

Suppose the nonzero labels cover \(F\), and let \(0<W<V\) be tight.
If the nonzero labels in \(W\) cover \(F\), restrict the label space to \(W\).
Otherwise choose \(u_0\) avoiding these labels.
No point of \(u_0 A_W\) belongs to any of their domains.
In a class of \(V/W\) at most one label can meet this slice.
Indeed if \(u,v\) on the slice belong to \(D_x,D_y\) with \(x+y\in W\), then \(uv\in A_W\le A_{x+y}\) and (5) forces \(x+y=0\).

Use the space \(A_W\) in place of \(F\).
For the class \(\bar x=x+W\) take
\[
             A'_{\bar x}=A_W\cap A_x,\qquad
             D'_{\bar x}=\bigcup_{y\in\bar x}(u_0D_y\cap A_W).
\]
The first expression is independent of the representative by the intersection inclusion in both directions.
The second is empty or a single coset of the first by uniqueness on the slice.
The zero label has full domain and the nonzero ones still cover.
The intersection inclusion descends directly.
For (5) lift the two points to the slice with the representatives that match there.
Their product is unchanged by the common translation, so (5) upstairs gives the required three matches downstairs.
For \(W\le Z\le V\) we have
\[
                 r'(Z/W)=r(Z)-r(W)\ge\dim(Z/W).
\]
This proves the reduction.

Both operations preserve the corresponding part of a complete flag of tight subspaces when we choose \(W\) in that flag.
In dimension one the sole nonzero label has domain of size at most \(|F|/2\), and in dimension zero there are no nonzero labels.
Induction now excludes covers for a complete tight flag.
In dimension two a tight line gives the same reduction, while without a tight line the three domains together have size at most \(3|F|/4\).
Consequently in dimension three a cover requires strict rank inequality for every proper nonzero subspace.

## Disjoint lines and conjugation

Suppose that for a subgroup \(A\le F\) of codimension three, some domains indexed by \(i\) are inverse images of pairwise disjoint lines of distinct directions in \(F/A\).
Write \(u_i\in D_i\), let \(g_i\in F\) lift the nonzero direction of the line, and use (3) in the form
\[
       D_i=u_i A_i,\qquad A_i=A\langle g_i\rangle,\qquad
       k_i=h_i^{u_i}z_i,\qquad z_i\in A_i.                        \tag{6}
\]
Here \(D_i\) denotes the domain indexed by \(i\), \(h_i,k_i\) represent its two labels and \(A_i=C_F(h_i)=C_F(k_i)\).
All elements of \(A\) centralize these representatives and their \(F\)-conjugates.

Every three of the directions are independent modulo \(A\).
Otherwise three lines lie in the two cosets of a plane, and two in the same coset with distinct directions meet.
Every three corresponding labels in \(V\) are independent too.
If the sum of labels \(i,j\) were the third label \(l\), the coset \(D_iD_j\) would meet \(A_l\) by independence of the directions.
Then (5) would force \(D_i\cap D_j\ne\varnothing\).
By symmetry the same independence holds on the \(K\) side.

For \(i\ne j\) there are precisely two cosets of \(A_i A_j\) in \(F\).
Commutation inside \(H\) and inside \(K\) gives the respective equations
\[
 \begin{aligned}
   [h_i,h_j^v]&=1 &&(v\in A_i A_j),\\
   [h_i z_i,h_j^v z_j]&=1 &&(v\in u_i u_j A_i A_j).
 \end{aligned}                                                     \tag{7}
\]
The first equality follows by shifting the relation in \(H\), using \(A_i,A_j\) to fix the corresponding factors.
For the second, shift the relation in \(K\) by \(u_i\), then vary the shift in the same way.
The cosets differ since the lines are disjoint.

Consider the four-element set \(B_j=\{h_j^v:v\in F\}\).
Two different members cannot commute by (2) after a common conjugation.
Their product therefore has infinite order.
No member normalizes \(B_j\), since otherwise all members would do so by transitivity of \(F\).
In that case a positive power of the product of two distinct members would fix every member under conjugation by finiteness of the permutation group.
Each of the two members inverts that product, contradicting infinite order.
The same power argument shows directly that the product of two distinct members cannot normalize \(B_j\).

If \(z_j\in A\), every \(h_i\) with \(i\ne j\) normalizes \(B_j\).
Indeed (7) says that it either fixes \(h_j^v\) or sends it to \(h_j^{v z_i}\), since \(z_j\) centralizes both factors in (7).
It follows from (6) that every such \(k_i\) normalizes \(B_j\) too.

### Excluding four directions

Suppose there are four lines.
Their four labels in \(V\) have span of dimension at most three, since \(A\) centralizes all four representatives and the rank inequality applies.
Any three labels are independent, so the sum of the four is zero.
If some \(z_j\in A\), the product of the other three \(h_i\) equals \(h_j\) up to \(H\cap F\).
This would make \(h_j\) normalize \(B_j\), a contradiction.

Hence we can use \(z_i=g_i\) for all four directions by the choice of lifts.
The four lines partition the eight points of \(F/A\).
The product of all eight points is the identity there, and the product on each line is its direction, so \(g_1g_2g_3g_4\in A\).
Put \(X_i(j)=h_i^{g_j}\).
For distinct indices \(i,j,k,l\), the second equality of (7) at \(v=g_l\) gives
\[
                         h_i X_j(k)= X_j(l) X_i(j).                \tag{8}
\]
Indeed \(g_l\notin A_i A_j\), and conjugating \(X_j(l)\) by \(g_i\) gives \(X_j(k)\).

We use (8) twice and the fact that \(h_l\) commutes with \(X_j(l)\) to obtain
\[
              h_l h_i X_j(k)=X_j(l) X_i(k) X_l(i).
\]
Interchanging \(i,l\) leaves the left side unchanged, so
\[
 \begin{aligned}
         X_j(i)X_j(l)
             &=X_l(k)X_i(l)X_l(i)X_i(k)\\
             &=h_i X_l(j)X_i(j)h_l .
 \end{aligned}                                                     \tag{9}
\]
For the last equality conjugate \(h_l X_i(j)=X_i(k) X_l(i)\) by \(g_k\) to get \(X_l(k) X_i(l)=h_i X_l(j)\).
Conjugating \(h_l X_i(k)=X_i(j) X_l(i)\) by \(g_i\) gives \(X_l(i) X_i(k)=X_i(j)h_l\).

The last product in (9) commutes with \(h_j\) since \(h_j\) commutes with all of \(H\) and with \(g_j\).
As \(i,l\) vary, \(X_j(i),X_j(l)\) run through all ordered pairs of different members of \(B_j\) other than \(h_j\).
Conjugating by \(F\), each of three distinct members \(a,b,c\) commutes with the product of the other two.
Thus \(abc=bca=cab\) centralizes \(a,b,c\).
Its square is \((bc)^2\), which \(b\) both centralizes and inverts.
This contradicts the infinite order of \(bc\), proving part 3.

The group calculation is essential to this argument.
For example, take the abstract data of the slicing argument with \(F=V=\mathbb F_2^3\), here written additively.
For the labels \(100,010,001,111\), in that order, take the domains
\[
       \{000,100\},\quad \{001,011\},\quad
       \{110,111\},\quad \{010,101\}
\]
with \(A_x\) their directions and with negative signs.
Give all other nonzero labels empty domains and zero direction subspaces.
The rank is at least two on every one-dimensional subspace and three on every larger subspace.
Distinct nonzero labels have trivially intersecting direction subspaces.
The sum of two distinct nonzero labels with nonempty domains has zero direction subspace, so disjointness makes the hypothesis of (5) impossible for such a pair.
For the remaining pairs with matches (5) holds directly, with the zero label assigned full domain and positive sign.
These data pass (1) and the slicing conditions.

## Order eight

Suppose \(f=8\) and \(PQR=0\).
By (1), slicing and symmetry both outer quotient spaces have dimension three.
Thus \(H,K\) have order eight and both meet \(F\) trivially.
We may use the elements of \(H,K\) themselves as labels, with multiplication for label addition.
Every nonidentity label has domain empty, a point, or a line by strict rank on one-dimensional subspaces.
No two different nonidentity labels with line domains have the same direction, by strict rank on two-dimensional subspaces.
In particular their centralizers in \(F\) intersect trivially, as do those of any two different nonidentity matched labels.
This holds on either side.

### Overlapping domains

If two distinct nonidentity labels match at a point \(u\), their shifts in (3) both centralize both labels by the proof of (5).
Hence both shifts are trivial.
We can replace \(K\) by \(K^u\), transporting its character.
This replaces the matching point by the identity and translates all domains by \(u\), with the signs unchanged by (3).
Then \(W=H\cap K\) has dimension at least two.
All its labels have domains containing the identity and their signs are the character product on \(W\).

If \(W=H\) at most four labels are negative, so the union of their domains has size at most five.
Otherwise \(W\) has dimension two.
Choose \(x_0\in H\setminus W,\ y_0\in K\setminus W\).
The product \(T=y_0 x_0\) has infinite order.
Otherwise the two generators commute, giving with \(W\) a finite subgroup of order sixteen.
Every match \(y=x^v z\) with \(x\notin W\) has \(y\notin W\) by bijectivity and the identity matches on \(W\).
Thus \(yx=T w\) for some \(w\in W\), which centralizes \(T\).
Since \(z\) centralizes \(x,x^v\), conjugation by \(v\) inverts \(yx\), so it inverts \((yx)^2=T^2\).
There are at most four such \(v\in F\), since they form at most one coset of \(C_F(T^2)\) and any inverter lies outside this centralizer.
Within \(W\) at most two labels are negative and their domains through the identity cover at most three points.
This gives at most seven points in (1), a contradiction.

### Disjoint domains

All nonidentity labels with nonempty domain must now have negative sign, and their domains partition \(F\).
There is at least one line since there are only seven nonidentity labels.
Let \(s\) be the number of lines, so \(1\le s\le4\) and there are \(8-2s\) singleton domains.
Use (6) with \(A=\{1\}\), so each \(z_i\) is either \(1\) or \(g_i\).
A singleton label always has shift \(1\).
For a point \(u\) let \(h(u),k(u),z(u)\) be the representatives and shift of its unique nonidentity match.
In particular \(k(u)z(u)=h(u)^u\).
For each \(g\in F\) we have
\[
             [k(u)z(u), (k(ug)z(ug))^g]=1,                        \tag{10}
\]
since both elements are in \(H^u\).

### One or two lines

Fix a line \(i\) and write \(g=g_i\).
Translation by \(g\) pairs the six points outside \(D_i\).
Suppose all their shifts are trivial.
In \(K/\langle k_i\rangle\) join two classes if they arise from the ends of one of these pairs.
Each endpoint belongs to one of the three nonzero classes.
For joined classes with representatives \(a,b\) we have \([a,b^g]=1\) by (10), independently of representatives since \(k_i\) centralizes \(K,K^g\).
A loop would force \([a,g]=1\) by (2).
This is impossible for the actual label \(a\) at the endpoint because its domain has direction different from \(\langle g\rangle\) or is a singleton.
A class cannot be joined to both others either, because those two generate the quotient and would again give \([a,a^g]=1\).
Thus at most two classes occur, allowing at most four distinct exterior labels.
For \(s=1,2\) there are respectively six and five such labels.
This excludes \(s=1\), and also \(s=2\) if both shifts on the lines are trivial.

We need one more consequence of (10).
For distinct lines \(i,j\) with \(z_j=g_j\), put \(g=g_i\) and \(B=k_j g_j\).
Then
\[
                 C_G(B)\cap\langle k_i,k_j\rangle^g=\{1\}.          \tag{11}
\]
Indeed \(B\) cannot commute with \(k_i=k_i^g\) since \(g_j\notin C_F(k_i)\).
It cannot commute with \(k_j^g\) by (2), since \(g_j\) commutes with \(k_j^g\) and \(g\notin C_F(k_j)\).
If it commutes with \(k_i k_j^g\), expanding the equality gives
\[
                       k_i^{g_j}= k_i (k_j k_j^g)^2.
\]
Here \(k_i\) commutes with \(k_j,k_j^g\).
Both \(k_i^{g_j}\) and \(k_i\) commute with \(k_j\), so \(k_j\) both fixes and inverts \((k_j k_j^g)^2\).
This forces \(k_j,k_j^g\) to commute, again impossible.

If \(s=2\) and \(z_j=g_j\), translate the two points of \(D_j\) by the direction \(g_i\) of the other line.
The two translates are outside both lines and have distinct singleton labels \(a,b\) in \(K\).
By (10), \(B\) centralizes \(\langle a,b\rangle^g\).
This plane and \(\langle k_i,k_j\rangle^g\) in \(K^g\) have nontrivial intersection, contradicting (11).

### Three or four lines

For \(s=3\), the three line representatives form bases of \(H,K\) by the independence proved after (6).
Suppose first that \(z_j=1\) on some line.
For each singleton \(u\), write the match as
\[
                h(u)=N h_j^\alpha
                     =k(u)^u=M^u(k_j^u)^\beta,
                     \qquad \alpha,\beta\in\{0,1\},
\]
where \(N,M\) are products of the respective other two basis elements.
Both \(N\) and \(M^u\) normalize \(B_j\) by (7) and the action of \(F\).
Thus \(h_j^\alpha (k_j^u)^\beta\) normalizes \(B_j\).
But \(h_j\) and \(k_j^u=h_j^{u_j u}\) are different members of \(B_j\), since \(u\notin D_j\).
The normalizer argument after (7) forces \(\alpha=\beta=0\).
This leaves only the product of the other two \(H\) basis elements as a possible singleton label, whereas two distinct ones are needed.

Finally suppose all three shifts are nontrivial.
For either singleton \(u\), the other singleton is \(u g_1 g_2 g_3\), since multiplying all eight elements of \(F\) gives the identity.
The directions are independent, so \(u g_i\) lies on a line \(j\ne i\).
The three resulting unordered pairs \(\{i,j\}\) are different.
Indeed a reversed pair would put \(u g_i g_j\) on both lines.
By (10) and (11), \(k(u)\) lies outside \(\langle k_i,k_j\rangle\) for each pair.
Only \(k_1 k_2 k_3\) is available, contradicting distinctness of the two singleton labels.
The case \(s=4\) was excluded in part 3.
This proves the assertion at order eight.

## Current assessment

[Selected decision](#decision-reviewed-affine-covers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T16:27 |
| status | open |
| reason | The proposed affine cover criterion, the slicing argument and the use of conjugation to exclude four directions and all order eight cases await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The signed cover criterion, reduction at tight subspaces, exclusion of four directions and nonvanishing at order eight under the stated restriction on every finite subgroup. |
| argument | [Matching equations](#the-matching-equations) | Double cosets, the sign and the group algebra coefficients. |
| argument | [Products](#products-of-matches) | The two-point implication (5), closure and the test for vanishing. |
| argument | [Slicing](#slicing-at-a-tight-subspace) | The rank inequality, centralizer intersection formula and descent of the unsigned conditions. |
| argument | [Disjoint lines](#disjoint-lines-and-conjugation) | Independence, normalizers, the four-direction identity and the abstract cover that fails the group test. |
| argument | [Order eight](#order-eight) | Intersecting domains, all disjoint partitions, and the use of (10) and (11). |
| support | [C800](Yin_C_A0800_v1.md#decision-reviewed-three-projections) | The three-projection question and its relevance to A0005. The matching test used here is proved directly. |

### Decision reviewed-affine-covers

| Field | Value |
| --- | --- |
| date | 2026-12-16T16:35 |
| status | proved |
| reason | The two-point matching identity gives the signs and permits slicing. The conjugation identities exclude four distinct line directions in the stated quotient configuration and the remaining overlap and partition cases at order eight under the full finite subgroup restriction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The signed cover criterion, reduction at tight subspaces, exclusion of four directions and nonvanishing at order eight under the stated restriction on every finite subgroup. |
| argument | [Matching equations](#the-matching-equations) | Double cosets, the sign and the group algebra coefficients. |
| argument | [Products](#products-of-matches) | The two-point implication (5), closure and the test for vanishing. |
| argument | [Slicing](#slicing-at-a-tight-subspace) | The rank inequality, centralizer intersection formula and descent of the unsigned conditions. |
| argument | [Disjoint lines](#disjoint-lines-and-conjugation) | Independence, normalizers, the four-direction identity and the abstract cover that fails the group test. |
| argument | [Order eight](#order-eight) | Intersecting domains, all disjoint partitions, and the use of (10) and (11). |
| support | [C800](Yin_C_A0800_v1.md#decision-reviewed-three-projections) | The three-projection question and its relevance to A0005. The matching test used here is proved directly. |
| review | [R758](../audits/reviews/Yin_R_A0758_v1.md#finding) | The matching equations, signs, slicing, four-direction obstruction and all cases for order eight. |
