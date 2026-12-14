---
author: Yin
---

# A finite presentation for coloring models with a bounded torsion-free index

The main agent for Yin developed this construction on 14 December 2026 UTC for the [torsion-free lower bounds in A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S28](../strategies/Yin_S_A0028.md#mechanism).
The [finite presentation of C492](Yin_C_A0492_v1.md#a-finite-presentation) detects an involution killed by every finite quotient.
Its detection is impossible in a virtually torsion-free quotient.
We instead put the square of a central element in a smaller Kazhdan subgroup and detect a commutator with a letter centralizing the smaller subgroup.
In a finite coloring model we keep the middle diagonal algebra free and let just the off-diagonal entries use the matrices on the model.
This gives a bound for the index of a torsion-free subgroup independent of the model size.

## Statement

Take finite local data as in [C492](Yin_C_A0492_v1.md#local-coloring-rules).
Thus \(\langle S\mid R\rangle\) is a finite presentation, \(A\) is a nonempty finite alphabet, \(W\) is the word ball of a specified positive radius in \(F(S)\), and \(\mathcal A\subseteq A^W\) is the list of allowed patterns.
An exact finite model consists of a nonempty finite set \(X\), an action by permutations \(\sigma\) satisfying \(R\), and a coloring \(c:X\to A\) for which \((c(\sigma(w)y))_{w\in W}\in\mathcal A\) at every \(y\in X\).
All actions are on the left, so the rightmost word letter acts first.

One can compute a finite presentation \(P\), words in this presentation and a distinguished word \(w_*=[x,j]\), where \([a,b]=aba^{-1}b^{-1}\), with the following properties.

* There are designated finitely generated Kazhdan subgroups \(\Theta\le\Delta\le P\), with generators specified by words.
  There are \(a_\alpha\) for \(\alpha\in\mathcal A\) and \(j\) in the center of \(\Delta\), with \(j^2\in\Theta\).
  The word \(x\) centralizes \(\Theta\).
  The letters \(g_s\) for \(s\in S\), \(d_\alpha\) and \(b_0\) normalize \(\Delta\), fix \(j\) by conjugation and satisfy the relators \(R(g_s)\) for the \(g_s\).
  Write the central subgroup additively and let \(a=\sum_\alpha a_\alpha\).
  With a dot for conjugation the relations include
  \[
  \begin{split}
     d_\alpha\cdot a_\beta&=
       \begin{cases}2a_\beta&\alpha=\beta,\\ a_\beta&\alpha\ne\beta,\end{cases}
       \qquad b_0\cdot a=a+j,\\
     g_s\cdot\sum_{\alpha:\ \alpha(ws)=i}a_\alpha
        &=\sum_{\alpha:\ \alpha(w)=i}a_\alpha
                      \qquad(s\in S,\ w,ws\in W,\ i\in A).           \tag{1}
  \end{split}
  \]
  The same requirements hold on the images in every quotient, with \(w_*\) allowed to die.
* Suppose an exact finite model is given for which \(\sigma\) factors through a marked quotient \(\Lambda_0\) of \(\langle S\mid R\rangle\).
  Suppose \(\Lambda_0\) is sofic and has a normal torsion-free subgroup of index at most \(B\).
  Then some sofic quotient of \(P\) detects \(w_*\) and has a normal torsion-free subgroup of index at most
  \[
                           B\,|{\rm GL}_7(\mathbb F_3)|^2 .          \tag{2}
  \]
  In this quotient \(w_*\) and \(j\) both have infinite order.

The algorithm does not require the exact model, the factorization or the number \(B\).
The hypothesis on \(\Lambda_0\) in the second assertion controls the contribution of the acting permutations to the index in (2).
It will be used with a fixed bound for the [binary table construction of C494](Yin_C_A0494_v1.md#the-table-of-binary-functions).

## Argument

### Two Kazhdan subgroups and their words

If \(\mathcal A=\varnothing\), use the trivial presentation with all words trivial.
The second assertion is then vacuous.
Otherwise put \(L=\mathbb Z[t,t^{-1}]\) and take the free unital associative \(L\)-algebra \(B_0\) with central coefficients and symbols
\[
           p_\alpha\ (\alpha\in\mathcal A),\qquad
           q_s^+,q_s^-\ (s\in S),\qquad w_0,\ y_1,\ y_2 .
\]
For a unital \(L\)-algebra map \(\psi:B_0\to B_1\) use the following triangular ring \(\mathcal T_\psi\).
An element has entries \((r,b,u,v,z)\) in \(L,B_0,B_1^2,B_1,B_1^2\), respectively.
The two pairs are columns.
Addition is entrywise and multiplication is
\[
 \begin{split}
 (r,b,u,v,z)(r',b',u',v',z')
      =\big(&rr',bb',\ r u'+u\psi(b'),\
              \psi(b)v'+v r',\\
             &r z'+u v'+z r'\big).                                 \tag{3}
 \end{split}
\]
Indeed this is the subring of the direct product of \(B_0\) and the upper triangular block matrices
\[
                       \begin{pmatrix}
                           r I_2&u&z\\
                           0&\psi(b)&v\\
                           0&0&r
                       \end{pmatrix}
\]
with the indicated common middle diagonal and scalar entries, keeping \(r\) also as a separate coordinate if necessary.
Write \(U(u),V(v),Z(z)\) for the single off-diagonal entries.
In particular \(U(u)V(v)=Z(uv)\), \(V(v)U(u)=0\), and the \(Z\)-block is central and square-zero.

Start with \(\psi\) the identity of \(B_0\).
Use as ring generators over \(\mathbb Z\) the central scalar matrices of \(t,t^{-1}\), the middle diagonal elements for \(1\) and each free symbol, \(U(e_1),U(e_2)\) for the two standard columns and \(V(1)\).
Together with the unit they generate all coordinates in (3) by left or right multiplication and addition.
Use the [explicit Kazhdan cover in EJZ10, Theorem 6.9, pp. 39–40](../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) of the elementary group of size seven on this ring.
The coefficient ring for the theorem is \(\mathbb Z\) with basis \(1\), and the finite generators and relations (E1)–(E6) there are computable from our list.
Call this cover \(\Delta_*\).
A ring expression specifies a word lifting the elementary matrix \(e_{ih}(r)=I+rE_{ih}\) by the root addition and commutator identities in [C492](Yin_C_A0492_v1.md#a-finite-presentation).
For \(u\in B_0^2\) it also gives a word lifting
\[
                          z(u)=(1+Z(u)) I_7 .
\]
Indeed \([e_{ih}(U(u)),e_{hi}(V(1))]=I+Z(u)E_{ii}\) for \(i\ne h\), by the two product identities, and we multiply these words over all \(i\).

Choose words
\[
                a_\alpha\ \text{over } z(e_1 p_\alpha w_0),
           \qquad j\ \text{over } z(e_2 t^{-1} w_0).               \tag{4}
\]
Use a second Kazhdan cover \(\Theta_*\) by the same theorem for the constant subring of the initial ring generated by the unit, the middle diagonal for \(1\), \(U(e_2 w_0)\) and \(V(1)\).
Identify its elementary generators with the corresponding words in \(\Delta_*\), imposing its relators on these words.
These words include lifts of the relevant elementary generators with entry \(1\).
Let \(j_0\) be the word in this smaller cover for \(z(e_2 w_0)\) computed by the same commutator formula.

In the desired presentation impose that \(a_\alpha,j\) commute with the generators of \(\Delta_*\) and that \(j^2=j_0\).
Adjoin \(x\) centralizing the smaller cover generators.
These are finite lists of relations.
The images of the two covers are the required \(\Delta\) and \(\Theta\).
We impose the square relation on the group to account for the later specialization at two.

### The normalizing letters

Adjoin \(g_s,d_\alpha,b_0\).
Their conjugations and inverse conjugations on every elementary generator of the large cover are prescribed by words using the following substitutions in (3).
In all cases keep \(r,b,v\) unchanged and apply the indicated left multiplication to **both** \(u\) and \(z\).

* For \(g_s\) multiply the two entries on the left by \(q_s^+\), and for its inverse by \(q_s^-\).
* For \(d_\alpha\) use the diagonal matrix with entries \(1+(t-1)p_\alpha,\ 1\), replacing \(t\) by \(t^{-1}\) for the inverse operation.
* For \(b_0\) use \(I_2+t^{-1}E_{21}\), and for its inverse \(I_2-t^{-1}E_{21}\).

Only words on the finite ring generators are needed.
The substitutions do not have to define inverse automorphisms in the free algebra.
They will give inverse actions in the model below.
The relations in both directions force normalization in the presentation.
Also require all these letters to fix \(j\) by conjugation, impose \(R(g_s)\) and (1), and take the resulting finite presentation as \(P\).
The first assertion now holds since images of Kazhdan groups have property (T) by pulling back unitary representations.

### Specialization on a finite coloring model

Fix an exact model, enumerate \(X\) with \(m=|X|\), and take \(B_1=M_m(L)\).
Define \(\psi\) by
\[
 \begin{split}
        p_\alpha&\longmapsto
          \text{diagonal projection onto the points with pattern }\alpha,\\
        q_s^\pm&\longmapsto \text{the permutation matrix of }\sigma(s)^{\pm1},\\
        w_0&\longmapsto W_0\quad\text{with every entry of } W_0\text{ equal to one},\\
        y_1,\ y_2&\longmapsto
                \text{an }m\text{-cycle matrix and one coordinate projection}.
 \end{split}
\]
The last two images generate all matrix units, by conjugating the projection and multiplying by powers of the cycle.
Thus \(\psi\) is onto.
This definition includes \(m=1\).
Mapping the off-diagonal entries by \(\psi\), and keeping \(r,b\) unchanged, maps the initial ring onto \(\mathcal T_\psi\).
In particular the large cover maps onto its full elementary group.

Let
\[
 \begin{split}
      J_2&=\{(u,v)^t\in B_1^2:u(2)=v(2)=0\},\\
      \Gamma&=\operatorname{EL}_7(\mathcal T_\psi)/z(J_2).
 \end{split}                                                         \tag{5}
\]
Evaluation here is in \(M_m(\mathbb Z[1/2])\).
All \(z\)-elements in (5) are in the elementary group by the commutator formula.
The central quotient on this block retains both coordinates additively, with no further identifications.
Write \(\Theta_X\) for the smaller image.
In \(\Gamma\), the word \(j\) has central value \((0,W_0/2)^t\) and \(j_0\) has value \((0,W_0)^t\).
Thus the square relation holds and \(j\) has infinite order.
The element \(a\) has value \((W_0,0)^t\).

Write \(\Pi\) for the image of the permutation action.
Use the group \(M\) of triples \((k,f,\pi)\) with \(k\in\mathbb Z^X,\ f\in L^X,\ \pi\in\Pi\), and law
\[
 (k,f,\pi)(h,g,\lambda)
         =(k+\pi h,\ f t^{\pi h}+\pi g,\ \pi\lambda) .             \tag{6}
\]
Products of vectors and powers on the right are coordinatewise and permutations act by transport.
Act on \(u,z\) by the two-by-two matrix with \(m\)-square blocks
\[
       \begin{pmatrix}
           \operatorname{diag}(t^k)&0\\ \operatorname{diag}(f)&I_m
       \end{pmatrix}
       \begin{pmatrix}P_\pi&0\\0&P_\pi\end{pmatrix}
\]
on the left, with \(P_\pi\) the permutation matrix of \(\pi\).
Matrix multiplication gives (6).
This is an action by ring automorphisms by (3), since it commutes with the right multiplication on \(u\) and respects \(uv'\).
In particular it acts trivially on the **free** middle diagonal.
Each matrix is invertible also after evaluating at two, so the action preserves \(z(J_2)\) and gives automorphisms of \(\Gamma\).

Use \(\sigma(s)\) for \(g_s\), the exponent vector of the pattern \(\alpha\) for \(d_\alpha\), and \(f\) constantly \(t^{-1}\) for \(b_0\), taking all unspecified coordinates neutral.
These assignments in \(M\) give the prescribed actions on the elementary generators.
They fix \(j\), since the rows of \(W_0\) coincide.
In (1) the dilations double precisely the indicated pattern at evaluation two and the shear adds \(W_0/2\) in the second coordinate of \(a\).
For a pattern at a point \(y\), the color at \(ws\) equals the color at \(w\) for the pattern at \(\sigma(s)y\).
Left permutation of the selected rows of \(W_0\) therefore gives the last relation.
All relations hold so far in \(\widetilde G=\Gamma\rtimes M\) with \(x\) still to be assigned.

### The index contributed by the triangular part

Project the two diagonal coordinates \(r,b\) of each entry to obtain matrices over \(L,B_0\).
The central quotient does not affect them.
For both, evaluate \(t\) at \(1\), the free symbols at \(0\) when present, and reduce modulo \(3\).
This gives a homomorphism
\[
             \Gamma\longrightarrow {\rm GL}_7(\mathbb F_3)^2         \tag{7}
\]
invariant under \(M\).
We check that its kernel is torsion-free.

For a finite-order element in this kernel, first take the diagonal evaluations before reduction modulo \(3\).
A finite-order integer matrix congruent to the identity modulo \(3\) is the identity by the [binomial argument of C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action).
Indeed a nonidentity such matrix of prime order \(p\) would be \(I+3^l D\) with \(l\ge1\) and some entry of \(D\) prime to three.
The term \(p3^l D\) in its \(p\)-th power has strictly smaller three-adic order than all later terms, including for \(p=3\).
Any nontrivial finite order would give a nonidentity prime-order power.

Both diagonal matrices before evaluation are also identity.
To see this embed \(B_0\) into formal series over \(\mathbb Z\) in its free symbols and a central variable \(u=t-1\).
Replace \(t^{-1}\) by the geometric series for \((1+u)^{-1}\).
Clearing a power of \(t\) gives injectivity by the reversible change of polynomial variable, also for the subring \(L\).
For a matrix with identity constant term, its first nonzero homogeneous correction in the total degree of \(u\) and the free symbols is multiplied by the positive exponent on taking a power.
It cannot disappear.

Now a lift of the element to the elementary group is \(I+D\) with entries of \(D\) in the strict off-diagonal ideal of (3).
This ideal has cube zero.
If a positive power lies in \(z(J_2)\), both its \(U,V\) blocks vanish.
They are the original blocks multiplied by that positive integer and the underlying additive groups are torsion-free.
Thus \(D\) has only \(Z\)-entries and squares to zero.
A positive integer multiple of \(D\) being a scalar \(Z\)-matrix from \(J_2\) means \(D\) itself has that form.
Indeed each off-diagonal matrix entry and every difference of diagonal entries must vanish, and the common entry evaluates to zero at two.
This proves torsion-freeness of the kernel of (7).

### Finite tables separating the smaller subgroup from the root

We construct maps \(\theta_n\) from \(\Gamma\) to finite groups \(D_n\) which are injective and multiplicative on each fixed finite multiplication table for all large \(n\).
There will be subgroups \(K_n\le D_n\) such that each element of \(\Theta_X\) maps into \(K_n\) eventually, whereas \(j\) does not.
This does not require these maps to be homomorphisms on the whole group.

Put \(m_n=2^{2n}\), \(d_n=2n+1\), and
\[
      L_n=(\mathbb Z/m_n\mathbb Z)[t]/(t^{d_n}-1),
                            \qquad B_{1,n}=M_m(L_n).
\]
Use the finite image of \(B_0\) under the simultaneous maps
\[
        B_0\longrightarrow
        B_{1,n}\times L_n\langle\text{free symbols}\rangle/
                         (\text{all words of length greater than }n).
\]
The first map uses \(\psi\) followed by reduction, the second is formal truncation.
The image \(B_{0,n}\) maps onto \(B_{1,n}\) by its first projection.
Use (3) with \(L_n,B_{0,n},B_{1,n}\) and this map.
It is a finite ring receiving the original one.
Any fixed finite list of nonzero entries in the original coordinates stays nonzero eventually by the Laurent exponent range, free word length and growth of the modulus.
The second component is used for testing the middle diagonal, even when \(\psi\) annihilates an entry.

On \(L_n\) use the additive map
\[
           \varphi_n:L_n\longrightarrow \mathbb Q/2^n\mathbb Z,
                      \qquad t^i\longmapsto 2^i\quad(-n\le i\le n).
\]
These exponents represent a basis modulo \(m_n\), and \(m_n2^{-n}=2^n\) gives well-definedness.
Apply it entrywise on the pair of matrices in the \(Z\)-block.
Use the finite elementary group on the finite ring, quotiented by the central subgroup of scalar \(Z\)-matrices \(z(u)\) with \(\varphi_n(u)=0\), as \(D_n\).
This additive map need not preserve products.

Choose representatives for \(\Gamma\) in the original elementary group, using the specified lift of \(j\).
Reduce them to \(D_n\) to define \(\theta_n\).
For any fixed word on representatives, reduction is identity in \(D_n\) eventually exactly when its original product lies in \(z(J_2)\).
Indeed the required form \(z(u)\) is a finite list of zero and equality tests on the entries after subtracting the identity, all detected as above.
For such a matrix \(\varphi_n\) is evaluation at two modulo \(2^n\mathbb Z\) on the fixed Laurent entries for all large \(n\).
This eventually detects every fixed nonzero evaluated entry.
Apply the word test to differences and products to obtain the asserted finite tables.

Let \(K_n\) be generated by the reductions of the specified smaller cover generators.
Their entries use constant Laurent polynomials and integer matrices on the off-diagonal blocks, with constant integer middle entries.
This condition is closed under their products and inverses, since the elementary generators have elementary inverses.
If the image of the specified lift of \(j\) agreed with any such product, that product before the last central quotient would itself be of the form \(z(u)\) since the lift and the kernel are of that form.
Its second coordinate under \(\varphi_n\) has only integral entries modulo \(2^n\mathbb Z\).
The second coordinate for \(j\) has all entries \(1/2\), impossible.
This argument applies to arbitrary products, including products of length depending on \(n\).
Conversely an element of \(\Theta_X\) agrees in \(\Gamma\) with some fixed such product and so maps eventually to \(K_n\) by the word test.

After taking a subsequence each membership bit \(\mathbf1_{\{\theta_n(\gamma)\in K_n\}}\) stabilizes, since \(\Gamma\) is countable.
Let \(K\) consist of the elements whose bit tends to one.
It is a subgroup by the finite tables, and
\[
                              \Theta_X\le K,\qquad j\notin K.       \tag{8}
\]
No equality of \(K\) with \(\Theta_X\) is needed.

### A sofic group with a commuting letter

Take
\[
          V=\mathbb Z^{(\widetilde G/K)},\qquad
          L_* = V\rtimes\widetilde G
\]
using left translation on cosets.
Send \(x\) to the basis vector at \(K\).
It centralizes \(\Theta_X\), and its commutator with \(j\) is the difference of distinct basis vectors by (8).
In particular the commutator has infinite order.

We show \(V\rtimes\Gamma\) has injective finite models on finite multiplication tables.
The \(\Gamma\)-orbits in \(\widetilde G/K\) are the sets of cosets with fixed \(M\)-component \(u\).
Writing \(\alpha_u\) for the action on \(\Gamma\), the orbit containing \(uK\) has stabilizer \(\alpha_u K\).
For any finite list of such orbits use the product of the finite groups \(D_n\) indexed by that list.
Represent each tested \(\gamma\in\Gamma\) by the tuple with components \(\theta_n(\alpha_u^{-1}\gamma)\), including also the coordinate \(u=1\) for separation.
For the orbit indexed by \(u\) map a finite list of sites \(\gamma uK\) to
\(\theta_n(\alpha_u^{-1}\gamma)K_n\) in a separate copy of \(D_n/K_n\).
The chosen representatives give exactly the correct equalities, inequalities and actions on those finite lists eventually, by the finite tables and the definition of \(K\).
Use the finite direct sum of cyclic lamp groups of size growing to infinity on this disjoint union of finite sets, with componentwise permutation by the product of the \(D_n\).
For any finite table in \(V\rtimes\Gamma\), include all the needed lamp sites, their indicated translates and all needed elements of \(\Gamma\).
The resulting elements of the finite semidirect product then give the correct products and are distinct where required.
This is the asserted local embedding in finite groups.

The group \(M\) has a left Følner sequence as in [C492, (6)–(7)](Yin_C_A0492_v1.md#an-exact-model-supplies-a-sofic-quotient).
In (6) take every permutation, exponent vectors in \([-n,n]^X\) and all Laurent vectors supported in \([-2n,2n]\) with coefficients in \([-n,n]\).
For a fixed left multiplier the exponent vector is permuted and translated by a bounded amount.
For each vector still in the box only a bounded number of coefficients of the permuted Laurent vectors are translated, by bounded integers at exponents in the permitted range for all large \(n\).
The proportion lost tends to zero.
The group \(L_*=(V\rtimes\Gamma)\rtimes M\) is therefore sofic by the [finite table and Følner argument of C492](Yin_C_A0492_v1.md#an-exact-model-supplies-a-sofic-quotient).
Concretely, for a given finite list take the needed conjugates of elements of \(V\rtimes\Gamma\) by the inverses of all points of a large Følner set and the finite products in that test.
Embed this table into a finite group \(D'\).
For \((z,u)\) in the list use the partial permutation on the Følner set times \(D'\) sending
\[
                   (v,d)\longmapsto
                (uv,\theta((uv)^{-1}\cdot z)d)
\]
when \(uv\) is in the set.
Here \(\theta\) is the chosen table embedding.
The table for successive multipliers gives the multiplication rule on the common domain.
A nonidentity element moves every interior point, by the first coordinate or by a regular translation.
Arbitrary completions to permutations therefore give the required sofic approximations.

### Keeping a normal torsion-free subgroup of bounded index

Use \(L_*\times\Lambda_0\) as target, adding to each \(g_s\) its corresponding marking in \(\Lambda_0\) and to every other generator the identity in this factor.
This respects every relation since the marking satisfies \(R\).
The product is sofic by taking products of the finite permutation sets for the two factors, and the same is true of the image of \(P\) by restriction.
Denote this image by \(Q\).
In particular \(w_*\) and \(j\) have infinite order by their first coordinates.

For every element of \(Q\), its permutation component in \(\Pi\) agrees with the image of its \(\Lambda_0\)-component under the given factorization of \(\sigma\), by the assignment of the generators.
Map \(Q\) to \({\rm GL}_7(\mathbb F_3)^2\) by (7), killing the lamps and the \(M\)-component, and simultaneously map to the quotient of \(\Lambda_0\) by its normal torsion-free subgroup.
The first map is a homomorphism since \(M\) fixes both diagonal coordinates.
The common kernel has index at most (2).
For a finite-order element in the kernel its \(\Lambda_0\)-component is trivial, hence its permutation component is trivial.
The subgroup of \(M\) with trivial permutation is torsion-free by projection to the exponent vectors and then by the additive law on the Laurent entries in (6).
Thus its whole \(M\)-component is trivial.
The \(\Gamma\)-component is now of finite order and in the kernel of (7), so is trivial as well.
Only the torsion-free abelian lamps remain.
This proves the assertion.

### Source coverage and limits

The [integer case of EJZ10, arXiv v2, Theorem 6.9](../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) was checked on pp. 39–40.
We accept the Kazhdan cover theorem at statement level, with no numerical estimate required.
The proof of [C492](Yin_C_A0492_v1.md#an-exact-model-supplies-a-sofic-quotient) supplies the central commutator word and the Laurent reduction and Følner constructions in the form adapted here.
The two simultaneous middle reductions and the subgroup separation in (8) are needed because the smaller subgroup must contain the square but exclude the chosen infinite-order element.
The permutation action on each model was kept separate from the free diagonal blocks.
We made no assumption of permanence of soficity under an arbitrary extension with amenable kernel.
The normal group used in the Følner construction has its own finite multiplication tables.

## Current assessment

[Selected decision](#decision-reviewed-bounded-index)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T03:26 |
| status | open |
| reason | The presentation, exact witness, nested Kazhdan subgroups, local coset models and bounded-index assertion await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Computable data with (1), the assumption on the exact action and the index bound (2) with infinite-order detection. |
| argument | [Argument](#argument) | Whole proof including (3)–(8), the finite tables, the larger subgroup chosen by limits and both semidirect products. |
| dependency | [EJZ10](../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) | Theorem 6.9 on pp. 39–40 applied twice to associative rings over the integers at size seven. |
| dependency | [C492](Yin_C_A0492_v1.md#a-finite-presentation) | Local coloring convention, elementary words and the [Laurent reduction and Følner construction](Yin_C_A0492_v1.md#an-exact-model-supplies-a-sofic-quotient). |
| dependency | [C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | The integer congruence calculation, reproduced at size seven. |
| support | [C494](Yin_C_A0494_v1.md#the-table-of-binary-functions) | Intended type of exact finite model. |

### Decision reviewed-bounded-index

| Field | Value |
| --- | --- |
| date | 2026-12-14T03:46 |
| status | proved |
| reason | The free diagonal block controls the index independently of the size of the model. The two reductions of that block and additive evaluation in the center preserve the tested tables and separate the chosen root from the smaller subgroup. The resulting lamp supplies the detected commutator. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Computable data with (1), the assumption on the exact action and the index bound (2) with infinite-order detection. |
| argument | [Argument](#argument) | Whole proof including (3)–(8), the finite tables, the larger subgroup chosen by limits and both semidirect products. |
| dependency | [EJZ10](../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) | Theorem 6.9 on pp. 39–40 applied twice to associative rings over the integers at size seven. |
| dependency | [C492](Yin_C_A0492_v1.md#a-finite-presentation) | Local coloring convention, elementary words and the [Laurent reduction and Følner construction](Yin_C_A0492_v1.md#an-exact-model-supplies-a-sofic-quotient). |
| dependency | [C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | The integer congruence calculation, reproduced at size seven. |
| support | [C494](Yin_C_A0494_v1.md#the-table-of-binary-functions) | Intended type of exact finite model. |
| review | [Independent finding R497](../audits/reviews/Yin_R_A0497_v1.md#finding) | The full presentation and both assertions including finite table maps, the factorization hypothesis, torsion, soficity and the bound. |
| support | [Congruence argument in R497](../audits/reviews/Yin_R_A0497_v1.md#torsion-in-the-triangular-quotient) | Morris, Mor15 version 1.0, Theorem 4.8.2, proof of Case 1 on pp. 66–67 for the classical integer calculation. |
| support | [Elek and Szabó](../literature/pdf/ES05.pdf#page=3) | Subgroups, products and extensions with amenable quotient, used here with direct approximation arguments. |
