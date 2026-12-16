---
author: Yin
---

# Conjugacy in normal nilpotent subgroups of a minimal support group

This draft investigates the remaining central obstruction.
Its orbit argument still requires comparison with the [local restrictions of C688](../claims/Yin_C_A0688_v1.md#statement) before use on an arbitrary first modular rank.

A delegated researcher for Yin developed this argument on 15 December 2026 UTC for [A0008](../tasks/Yin_T_A0008_v2.md#contract) and [S37](../strategies/Yin_S_A0037.md#next-step-and-decision-conditions).
The [finite section bound of C615 (4)](../claims/Yin_C_A0615_v1.md#statement) tests abelian normal subgroups of finite quotients that retain a prescribed finite subgroup.
It forces finite conjugacy under each bounded-exponent nilpotent normal subgroup, even when the commutators being detected lie deep in its lower central series.
The proof constructs finite sections with retractions that remove all but one chosen generator at a time.
The resulting bound on conjugacy depends on the nilpotent normal subgroup.
Finite quotients of these normal subgroups supply a sequence of permutation actions on restrictions of homomorphisms.
The [trace test of C618](../claims/Yin_C_A0618_v1.md#testing-the-kernel-of-an-action) can be iterated even if each action is finitary only on the preceding kernel.
This forces any remaining minimal support group to have a central element of order \(p\) killed by all finitary complex linear representations.

## Statement

Let \(V\) be a locally finite \(p\)-group satisfying the following consequence of minimality in [C615](../claims/Yin_C_A0615_v1.md#a-necessary-condition-on-a-minimal-subgroup).
For every \(g\in V\) there are a finite subgroup \(H_g\) containing \(g\) and a finite integer \(r_g\ge 0\) such that
\[
  \big|\{(gK)b(gK)^{-1}b^{-1}: b\in A\}\big|\le p^{r_g}
  \tag{1}
\]
whenever \(H_g\le F\le V\) is finite, \(K\trianglelefteq F\), \(K\cap H_g=\{1\}\) and \(A\trianglelefteq F/K\) is abelian.
The set in (1) has the same size with \(g\) replaced by \(g^{-1}\), since both homomorphisms on \(A\) have the same kernel.

For every normal nilpotent subgroup \(N\) of \(V\) of bounded exponent and every \(g\in V\),
\[
                             [N:C_N(g)]<\infty .
  \tag{2}
\]
An FC-group is a group in which every conjugacy class is finite.
In particular the normal closure in \(V\) of every finite subset is a nilpotent FC-group of bounded exponent.
Consequently \(V\) is a directed union of such normal subgroups, and each element of \(V\) acts by conjugation with a finite set of commutators on each of them.
For the application take a locally finite \(p\)-group \(U\) and a nonzero family \(b=(b_u)_{u\in U}\) over \(\mathbb Z_p\).
Write \(v_p(p)=1\), \(v_p(0)=+\infty\), \(E_j=\{u:v_p(b_u)<j\}\), and suppose
\[
        |E_j|<\infty\quad(j\ge1),\qquad
        \sum_{j\ge1}\frac{1}{1+\log_p(1+|E_j|)}=\infty.
\]
Assume for each \(j\ge1\) and every finite \(F\le U\) containing \(E_j\) that
\[
                 \mathbb Z_p F\left[p^{-j}\sum_{g\in F} b_g g\right]
                            \subseteq\mathbb Q_p F
\]
has a common lower bound for all its coefficient valuations, allowed to depend on \(j,F,b\).
Translate a nonzero coefficient to the identity as in [C618](../claims/Yin_C_A0618_v1.md#traces-of-the-bounded-algebra).
Then [C615, part 3](../claims/Yin_C_A0615_v1.md#statement) gives a countably infinite subgroup \(V\le U\) satisfying (1) with the same tests on the restricted family.
One can take \(1+|E_j|\) for the positive envelope, since this change preserves divergence.
Below, \(b\) and \(E_j\) on \(V\) refer to that restricted family and its visible sets.
We show that this \(V\) must have a central element of order \(p\) killed by all finitary complex linear representations.

## An idempotent and a finite set of relations

Suppose \(H\) is finite, \(T\) is an \(H\)-invariant subgroup of a nilpotent normal subgroup \(N\) of class \(c\ge1\) and exponent dividing \(e<\infty\), and \(\delta:T\rightarrow D\) is a homomorphism to a group with infinite image.
Fix \(m\ge1\).
We will find \(t_1,\ldots,t_m\in T\), all with \(\delta(t_i)\ne1\), such that sending any subset of these elements to the identity, fixing the rest and fixing \(H\) pointwise, gives an endomorphism of \(F=\langle H,t_1,\ldots,t_m\rangle\).

We use the ultrafilter multiplication and the Ellis–Numakura lemma as stated in [Krautzberger, Definition 2 and Theorem 1, pp. 631–632](../literature/pdf/Kra10.pdf#page=3).
Here is the proof for this application.
For ultrafilters \(\mathcal U,\mathcal W\) on \(T\) write
\[
  A\in\mathcal U\mathcal W
  \quad\Longleftrightarrow\quad
  \{u:\{w:uw\in A\}\in\mathcal W\}\in\mathcal U .
\]
This defines an ultrafilter by preservation of intersections and complements in the two successive tests.
Associativity follows by writing out the three successive tests and using associativity in \(T\).
In the topology with basic sets \(\{\mathcal U:A\in\mathcal U\}\) the space of ultrafilters is compact Hausdorff.
Indeed distinct ultrafilters are separated by a set and its complement, and a basic open cover without a finite subcover would give a family of complements with the finite intersection property, extendible to an ultrafilter by [the Zorn argument in C619](../claims/Yin_C_A0619_v1.md#passing-from-finite-subgroups-to-the-whole-group).
The product with fixed right factor is continuous by the displayed definition.

Take the nonempty closed subspace of ultrafilters containing \(T\setminus\delta^{-1}(S)\) for every finite \(S\subseteq D\).
Nonemptiness follows from the same finite intersection argument.
It is a subsemigroup because for fixed \(u\) the excluded values of \(\delta(w)\) in the inner test form a finite set.
By compactness and Zorn's lemma choose a minimal nonempty compact subsemigroup \(M\) in this subspace.
For \(a\in M\), \(Ma\) is again such a subsemigroup contained in \(M\), so \(Ma=M\).
Thus the nonempty closed subsemigroup \(\{u\in M:ua=a\}\) equals \(M\), giving \(aa=a\).
Fix this idempotent ultrafilter \(\mathcal U=a\).

For each \(m\)-tuple in \(T\) record the set of words with constants in \(H\) that become the identity on the tuple.
Only finitely many such sets occur.
Indeed the subgroup generated by the \(H\)-conjugates of the entries is normal in \(F\) and has at most \(s=m|H|\) generators.
Its lower central factor of weight \(j\) is abelian of exponent dividing \(e\) and generated by at most \(s^j\) iterated commutators, by bilinearity on lower central factors as in [C643 (8)](../claims/Yin_C_A0643_v1.md#the-group-of-relations).
The commutator calculation there works in any group, or one can pass to the group from a free presentation.
Thus \(|F|\le |H|e^{\sum_{j=1}^c s^j}\).
There are only finitely many multiplication tables up to this size with the entries and the elements of \(H\) marked.

Use successive \(\mathcal U\)-tests on \(m\) variables in their given order, the first test outermost.
One of the finitely many sets of relations just described occurs on a set belonging to this iterated ultrafilter.
Replace each variable by a product of an arbitrary nonempty subset of \(c+1\) new variables in increasing order, with the blocks for distinct variables disjoint and consecutive.
The chosen set of relations still occurs on a set belonging to the iterated ultrafilter on the \(m(c+1)\) variables.
Indeed unused variables have no effect, and a block of \(l\) used variables gives \(\mathcal U^l=\mathcal U\) by the product definition.
There are only finitely many choices of subsets.
Intersect the corresponding sets and the conditions that the full product in each block has nonidentity image under \(\delta\), which also belong to the iterated ultrafilter.
Fix a tuple in the intersection and write \(t_i\) for the full product of block \(i\).

## Deleting variables

Let a word \(w\) with constants in \(H\) be the identity at this tuple of full products.
Replace the \(i\)-th product by its subproduct indexed by \(J\subseteq\{1,\ldots,c+1\}\).
The result is the identity whenever \(J\ne\varnothing\).
We show the same for \(J=\varnothing\).

For the face multiplication and ordered coordinates compare [Konieczny, arXiv:1507.07370v2, pp. 10–11, (8) and Fact 2.17](../literature/pdf/Kon17--arxiv-v2.pdf#page=10).
We give the argument in the present abstract group setting without any Lie group hypotheses.
Write \(\gamma_j(N)\) for the lower central series starting with \(\gamma_1(N)=N\), and set \(\gamma_0(N)=N\).
On subsets \(I\) of \(\{1,\ldots,c+1\}\), let \(u^{[L]}\) be the function equal to \(u\in\gamma_{|L|}(N)\) when \(L\subseteq I\) and to the identity otherwise.
Under pointwise multiplication the commutator of \(u^{[L]}\) and \(v^{[R]}\) equals \([u,v]^{[L\cup R]}\), an allowed function by [the commutator inclusion of C643 (8)](../claims/Yin_C_A0643_v1.md#the-group-of-relations) and normality.
Here \([u,v]=uvu^{-1}v^{-1}\).
Every product can be written with one factor per subset, ordered by increasing cardinality with ties broken arbitrarily.
Indeed in this order the subgroup generated by any tail is normalized by earlier factors, since the union contains the later subset.
Induct from the last subset, collecting each subgroup of functions on the same face into one factor.
If the function is the identity at all proper subsets \(I\), evaluation in this order shows that the factor indexed by each such \(I\) is trivial.
The remaining factor is trivial too since \(\gamma_{c+1}(N)=1\).

Take \(I\) complementary to \(J\).
Moving the constants from \(H\) to the left of \(w\) replaces letters from \(N\) by \(H\)-conjugates, still in \(N\).
The resulting constant product belongs to \(N\), since \(w=1\) at the full tuple.
Each letter of the variable block now contributes a fixed \(u\in N\) when its coordinate \(j\) is absent from \(I\), and the identity otherwise.
This is the product of the constant \(u\) with \((u^{-1})^{[\{j\}]}\).
Inverse letters in the reversed products have the same description.
The word therefore gives a function of the type just considered and equals the identity at all proper \(I\).
It equals the identity at the full \(I\), which deletes \(t_i\).
Every relation at the original tuple is thus preserved by the deletion, giving an endomorphism of \(F\).
Composing these endomorphisms deletes any prescribed subset.

## Detecting an infinite conjugacy orbit

Suppose (2) fails for some \(N\).
Choose the least \(k\ge1\) for which some \(g\in V\) has infinitely many values of \([g,n]\) modulo \(\gamma_{k+1}(N)\) as \(n\) ranges over \(N\).
This is possible since the lower central series terminates.
Fix such a \(g\), put \(H=H_g\) and take
\[
         T=\{n\in N:[h,n]\in\gamma_k(N)\ \text{for all }h\in H\}.
\]
It is \(H\)-invariant and has finite index in \(N\) since it is the intersection of the inverse images of the fixed subgroups of the finitely many \(h\) on \(N/\gamma_k(N)\).
Each of those fixed subgroups has finite index by minimality of \(k\), since \([h,u]=[h,v]\) in the quotient precisely when \(v^{-1}u\) is fixed there.
Thus
\[
   \delta:T\longrightarrow\gamma_k(N)/\gamma_{k+1}(N),\qquad
                   n\longmapsto[g,n]\gamma_{k+1}(N)
\]
has infinite image.
Indeed \([g,ut]=[g,u]u[g,t]u^{-1}\), so finite image on \(T\) would give finite image on a finite union of its left cosets.
This identity also gives multiplicativity on \(T\), by centrality of \(\gamma_k(N)/\gamma_{k+1}(N)\) in \(N/\gamma_{k+1}(N)\).

Choose \(m>p^{r_g}\) and \(t_j,F\) by the preceding construction.
Put \(B_j=\langle h t_j h^{-1}:h\in H\rangle\), \(B=\langle B_1,\ldots,B_m\rangle\) and \(K=B'\).
Then \(B\trianglelefteq F\), \(K\trianglelefteq F\), and deleting all the variables kills \(B\) while fixing \(H\), so \(K\cap H=\{1\}\).
Each \(B_j\) has abelian image in \(N/\gamma_{k+1}(N)\) because its generators there differ from \(t_j\) by central elements.
For the retraction \(\pi_j\) deleting all variables except \(t_j\) we have
\[
             \pi_j(B)=B_j,\qquad
             \pi_j(K)=B_j'\le\gamma_{k+1}(N).
\]
But \(\pi_j([g,t_j])=[g,t_j]\notin\gamma_{k+1}(N)\), while \(\pi_j([g,t_i])=1\) for \(i\ne j\).
Therefore the \([g,t_i]\) give \(m\) distinct nonidentity values modulo \(K\), contradicting (1) on the normal abelian subgroup \(B/K\) of \(F/K\).
This argument allows nontrivial cross commutators \([B_i,B_j]\) modulo \(\gamma_{k+1}(N)\).

Finally let \(N\) be the normal closure of a finite subset of \(V\).
The [flag argument in C615](../claims/Yin_C_A0615_v1.md#a-necessary-condition-on-a-minimal-subgroup) bounds the nilpotency class of the normal closure of each member.
The product of these finitely many normal subgroups is nilpotent of class at most the sum of their classes.
Indeed for each factor occurring among the entries, the iterated commutator lies in its lower central subgroup of weight equal to its number of occurrences, by normality and the lower central commutator inclusion.
Such commutators of a given length and their conjugates generate the corresponding lower central subgroup of the product by expanding commutators of products.
The exponent of the abelianization of \(N\) divides a common multiple of the orders of the given generators, since their conjugates generate \(N\).
By bilinearity the same bound holds on each lower central factor.
Multiplying the bounds gives a finite exponent for \(N\).
Thus (2) applies, proving the FC assertion.

## A sequence of permutation actions

Assume now that \(V\) is countable and satisfies (1).
Write \(N\) for any normal closure of a finite subset of \(V\).
For a finite group \(Q\), consider the set
\[
        X(N,Q)=\{\rho|_{N'}:\rho:N\rightarrow Q
                           \text{ a homomorphism}\},
\]
on which \(V\) acts by precomposition with inverse conjugation.
Put \(K_0=V\).
Let \(K_1\) be the joint kernel of all actions of \(V\) by finitary permutations, meaning that each element moves only finitely many points.
For \(q\ge2\) take \(K_q\) to be the intersection of \(K_{q-1}\) with the kernels of the actions on \(X(N,Q)\) over all \(N\) and all \(Q\) of order \(q\).
Set \(K_\infty=\bigcap_{q\ge1}K_q\).
For each \(N\) and each \(Q\) of order \(q\), **every member of \(K_{q-1}\) moves only finitely many points of \(X(N,Q)\)**.

To prove this fix \(g\in K_{q-1}\).
If the assertion fails, take homomorphisms \(\rho_i:N\rightarrow Q\) whose restrictions to \(N'\) are distinct points moved by \(g\).
Pass to a pointwise convergent subsequence by diagonal extraction over the countable \(N\).
Its limit \(\rho\) is a homomorphism.
Each \(\rho_i\) is nontrivial on some member of the finite set \(\{[g,n]:n\in N'\}\), finite by (2).
It follows that \(\rho\) is nontrivial on some member too.
Consequently \(\rho\) is onto \(Q\), as a proper image would give a point moved by \(g\) at a smaller order.

Pick finitely many \(x_j\in N\) whose images generate \(Q\).
Their conjugacy classes in \(N\) are finite by (2).
Eventually \(\rho_i\) agrees with \(\rho\) on their union.
Then for every \(n\in N\) and every \(j\) we have
\[
  \rho_i(n)\rho(x_j)\rho_i(n)^{-1}
          =\rho_i(nx_jn^{-1})
          =\rho(n)\rho(x_j)\rho(n)^{-1}.
\]
Thus \(\rho(n)^{-1}\rho_i(n)\in Z(Q)\) for every \(n\), with one common lower bound on \(i\).
The maps agree on all commutators and hence on \(N'\), contradicting distinctness.

For \(g\in K_\infty\), \([g,N']\) lies in the kernel of every homomorphism from \(N\) to a finite group.
In particular it lies in \(Z(N)\), since the actions by conjugation on the individual finite conjugacy classes of \(N\) separate each noncentral element from the identity.
Any \(x\in V'\) is a finite product of commutators.
For any \(y\in V\) we can take \(N\) containing \(y\) and all their entries.
Thus \([g,x]\) commutes with every \(y\), proving
\[
              [K_\infty,V']\le Z(V),\qquad [K_\infty,V'']=1 .
              \tag{3}
\]
The second assertion follows since \(x\mapsto[g,x]\) is a homomorphism on \(V'\) by the first assertion.
In particular \(K_\infty\) has nilpotency class at most three.
If \(V\) is perfect, \(K_\infty\le Z(V)\).

Write \(Z_0(V)=1\), let \(Z_{i+1}(V)\) be the inverse image of the center of \(V/Z_i(V)\), and let \(Z_\omega(V)=\bigcup_{i<\omega}Z_i(V)\).
In fact \([K_\infty,V]\le Z_\omega(V)\).
For \(g\in K_\infty\), \(h,v\in V\), write \(x^v=vxv^{-1}\).
The image of \([g,h]^v=[g^v,h^v]\) modulo \(Z(V)\) equals that of \([g^v,h]\), by (3) and \(h^v h^{-1}\in V'\).
Only finitely many latter values occur, since \(g^v\) ranges in the normal closure of \(g\), where \(h\) has only finitely many commutators by (2).
Thus the normal closure of the image of \([g,h]\) in \(V/Z(V)\) is a finite \(p\)-group by local finiteness.
Conjugation on it factors through a finite \(p\)-group.
As in the [fixed point argument of C612](../claims/Yin_C_A0612_v1.md#passing-to-a-character-stabilizer), a nontrivial such normal subgroup contains a nontrivial fixed point.
Applying the same argument to the successive quotients by the fixed subgroups places this normal subgroup in a finite term of the upper central series of \(V/Z(V)\).
This proves the assertion.

## Recovering the sums on the joint kernel

Let \(b\) satisfy the single-copy boundedness tests and finite counts of [C618 (1)](../claims/Yin_C_A0618_v1.md#statement) on \(V\).
We prove
\[
                 \sum_{g\in K_\infty} b_{tg}=0 \qquad(t\in V).
                 \tag{4}
\]
It matters that the actions above need be finitary only on the previous kernel.
We detail the iteration to allow arbitrarily large orders \(q\).

For each finite \(F\le V\), call an integer-valued function \(w_F\) admissible here if it is an integral linear combination of ordinary permutation characters of \(F\).
Such functions are closed under products by the diagonal action on products of sets.
For a family of such functions, with no compatibility between different \(F\) required, write
\[
          S_F(q,w)=\sum_{g\in F\cap K_q} b_g w_F(g).
\]
We claim \(S_F(q,w)\) tends to zero \(p\)-adically as the finite subgroups increase by inclusion.
For \(q=0\) the [integral trace proof in C618](../claims/Yin_C_A0618_v1.md#traces-of-the-bounded-algebra) works separately on each \(F\) containing \(E_j=\{g:v_p(b_g)<j\}\), giving \(S_F(0,w)\in p^j\mathbb Z_p\).
Indeed the bounded algebra at precision \(j\) applied to a coordinate lattice spans a full invariant lattice for each permutation representation, so the trace of the divided generator is integral.

Assume the assertion for \(q-1\).
Fix a precision \(j\).
Choose finitely many actions used at step \(q\) that between them detect every label in \((E_j\cap K_{q-1})\setminus K_q\).
Take their disjoint union \(X\).
On \(X\) the elements of \(K_{q-1}\) each move finitely many points.
For each \(F\) take the union of the \(F\)-orbits of all points moved by members of \(F\cap K_{q-1}\).
This is a finite \(F\)-set, and the number \(d_F(g)\) of points moved by \(g\) there is admissible as the size minus the permutation character.
For \(g\in F\cap K_{q-1}\) it equals the full number \(d(g)\) of points moved in \(X\).

Choose \(m\ge j\) large enough that \(p^m\) exceeds every \(d(g)\) for \(g\in E_j\cap K_{q-1}\).
The [binomial polynomial in C618](../claims/Yin_C_A0618_v1.md#testing-the-kernel-of-an-action)
\[
             P(z)=\left((-1)^{p^m-1}\binom{z-1}{p^m-1}\right)^{p^m}
\]
takes integral values at nonnegative integers, equals one at zero and is zero for integers \(0<z<p^m\).
Clear its fixed denominators by a positive integer \(D\).
The functions \(D w_F P(d_F)\) are admissible.
By induction \(D S_F(q-1,w P(d))\) tends to zero, so the same holds after division by this fixed \(D\), with \(P(d)\) here evaluated as \(P(d_F)\).
Modulo \(p^j\) the result equals \(S_F(q,w)\), since only labels in \(E_j\cap K_{q-1}\) contribute and on them \(P(d_F)\) detects \(K_q\) exactly.
This proves the assertion at \(q\).
Take \(w_F=1\) and use [translation as in C618](../claims/Yin_C_A0618_v1.md#traces-of-the-bounded-algebra).
For each precision a single sufficiently large \(q\) separates all visible labels outside \(K_\infty\) from it.
This proves (4).

## The remaining central obstruction

Assume also the divergent count hypothesis of [C615](../claims/Yin_C_A0615_v1.md#statement).
Let \(L\) be the intersection of \(K_\infty\) with the kernels of all finitary complex linear representations of \(V\), where the difference from the identity has finite rank for each group element.
Then
\[
                     \sum_{g\in L} b_{tg}=0
                       \qquad(t\in V).
                     \tag{5}
\]
Indeed the proof of (4) also gives
\[
                \sum_{g\in K_\infty} b_{tg} f(g)=0
                 \qquad(t\in V)
\]
for any function \(f\) as in [C618 (4)](../claims/Yin_C_A0618_v1.md#traces-of-the-bounded-algebra), in the ring \(\widehat R\) used there.
Replace \(w_F\) throughout by \(w_F f|_F\).
The initial trace assertion holds for these products by tensoring the representations with the permutation representations, and the same induction uses only divisibility and cancellation of fixed integers in \(\widehat R\).
For passage to \(K_\infty\), first fix the target precision, then choose \(q\) for the visible labels as before, and finally enlarge \(F\) sufficiently for this fixed \(q\).
Every finitary complex linear representation has abelian image on \(K_1\) by [C619 (1)](../claims/Yin_C_A0619_v1.md#statement), hence also on \(K_\infty\).
The displayed vanishing for all translates is precisely the input of [C618 (5)–(8)](../claims/Yin_C_A0618_v1.md#characters-on-the-remaining-subgroup) with \(K_\infty\) as the remaining subgroup.
There the trace difference on a finite direct sum and its powers are such functions \(f\), and translations by members of \(K_\infty\) preserve that subgroup.
The [character separation in C618](../claims/Yin_C_A0618_v1.md#separating-finite-sets-by-the-characters) therefore yields (5), using the divergent count hypothesis in its last Fourier step.

The linear characters into \(p\)-power roots of unity separate points of the abelianization by [extension into a divisible group](../audits/literature/Hun74/Yin_U003.md#proof-audit).
Thus \(L\le V'\), and (3) makes \(L\) nilpotent of class at most two.
If \(b\ne0\), (5) forces \(L\ne1\).
In that case \(L\cap Z(V)\ne1\).
Indeed a noncentral element of \(L\) has a nontrivial commutator in \(L\cap Z_\omega(V)\), and taking successive nontrivial commutators with \(V\) decreases the finite upper central level until a nontrivial central element is reached.
Taking a power gives a central element of order \(p\) killed by every finitary complex linear representation, in particular by every finite-dimensional complex representation.
Consequently any minimal support group with center separated by such representations is excluded.
The obstruction concerns the group \(V\) obtained by restriction inside the original locally finite group, whose center can differ from that of the original group.
When \(V\) is perfect, (5) already gives zero sums over the center by grouping the cosets of \(L\).
The argument does not give the bounded algebra hypothesis of [C612 (4)](../claims/Yin_C_A0612_v1.md#the-algebraic-assertion) on the restriction to \(L\).

## Search scope

On 15 December 2026 the search for control of conjugacy in locally finite \(p\)-groups covered Fitting groups, local systems of normal FC-subgroups, finitary automorphisms, minimal non-FC groups and the McLain examples.
The results located on minimal non-FC groups assume extra conditions on proper subgroups that are not part of minimality in C615.
Searches for finite products and idempotent ultrafilters and for the face coordinates of Host–Kra cubes led to the cited passages in Krautzberger and Konieczny.
The first states the idempotent lemma and the second records the commutator identity and ordered face expansion.
Both steps needed here are proved above.
The search supplied no general restriction of the bounded algebra to the subgroup left by (5).
