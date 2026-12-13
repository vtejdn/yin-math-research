---
author: Yin
---
# Local coloring rules in sofic quotients of finitely presented groups

A research delegate for Yin developed this project deduction on 13 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v1.md#contract) along [S19](../strategies/Yin_S_A0019.md#route).
It uses the orders of central elements on individual expanding components, following [Burton and Juschenko](../literature/pdf/BJ26.pdf#page=4).
Independent dilations distinguish a single local pattern on most components.
An extra shear ensures that the central element for the selected pattern has even order.
The action on the components need not be free.

## Statement

### Local coloring rules

**Definition.**
Let \(\Lambda=\langle S\mid R\rangle\) be a finite presentation, with free group \(F(S)\).
Take a nonempty finite alphabet \(A\), the word ball \(W\) of radius \(l\ge1\) about \(1\) in \(F(S)\), and a list \(\mathcal A\subseteq A^W\) of allowed patterns.
On a nonempty finite set \(X\) choose a homomorphism \(\sigma:F(S)\to\operatorname{Sym}(X)\) and a coloring \(c:X\to A\).
Use left actions, with the rightmost letter acting first.
Count a point \(x\) as good if it satisfies
\[
    \sigma(r)x=x\quad(r\in R),\qquad
    \big(c(\sigma(w)x)\big)_{w\in W}\in\mathcal A .                  \tag{1}
\]
The error is the fraction of points that are not good.
An exact finite model has error zero, so its action factors through \(\Lambda\).
An \(\epsilon\)-model has error strictly less than \(\epsilon\).
No separation of different group elements is required.
A rule on any finite list of words can use this form by enlarging the ball.

### Conclusions

1. From these finite data one can compute a **finite presentation** \(P\) and a word \(j\) in its generators such that
   \[
   \begin{aligned}
      &\text{an exact finite model of (1) exists}\\
      &\quad\Longrightarrow
        \text{some sofic quotient of } P\text{ detects }j\\
      &\quad\Longrightarrow
        \text{there are }\epsilon\text{-models of (1) for every }\epsilon>0 .
   \end{aligned}                                                    \tag{2}
   \]
   Detection means that the image is different from the identity.
   In fact every finite quotient of \(P\) kills \(j\).

2. If the implication in A0007 holds, there is a total algorithm taking (1) and a positive rational \(\epsilon\) which returns yes whenever an exact finite model exists and no whenever there is no \(\epsilon\)-model.
   In the remaining cases either answer is allowed.
   On yes it supplies an \(\epsilon\)-model.
   In particular there is a computable bound on the size needed for the approximation whenever an exact finite model exists.

3. Consistent translation-invariant probability laws on all finite windows do not suffice in place of finite approximate actions.
   There is an instance with a shift-invariant probability measure on allowed colorings of \(\Lambda\) for which (1) has no \(\epsilon\)-model for some \(\epsilon>0\).

4. A sufficient condition for disproving A0007 concerns the number of possible displacements needed to realize subgroup tests in finite group actions.
   Let a test specify a finite set \(U\) of words in a finite alphabet of generators \(B\) and a list of allowed subsets of \(U\).
   On a nonempty finite \(B\)-permutation set, a point passes when the subset fixing it is allowed.
   Call the model perfect if all points pass.
   Consider a family of these tests with positive rational gaps \(\delta\) for which no total algorithm distinguishes existence of a perfect finite model from failure on at least a fraction \(\delta\) in every finite model.
   It would disprove A0007 to have a computable \(k\ge1\) from the test and gap such that in every perfect case there is a perfect model with the following additional structure.
   A finite group \(D\) acts on the same set, and each forward generator step is given pointwise by one of \(k\) fixed elements of \(D\), with the choice allowed to depend on the point and the generator.
   Use the inverse displacement on the reversed step.
   Whenever a tested word fixes a point, the product of its successive displacements is the identity **in \(D\)**.
   The order of \(D\) is unrestricted.
   This condition is automatic for a free \(D\)-action if the indicated choices of steps exist.

No such bound on the number of displacements is established here.
The argument gives neither a decision procedure for exact finite models nor a counterexample to A0007.

## Argument

### A finite presentation

For \(\mathcal A=\varnothing\) use the trivial group with a generator \(j\) killed by a relator.
Otherwise let \(L=\mathbb Z[t,t^{-1}]\) and take the free associative unital \(L\)-algebra \(B_0\) on symbols
\[
           p_\alpha\ (\alpha\in\mathcal A),\qquad
           q_s^+,q_s^-\ (s\in S),\qquad y_1,y_2 .
\]
For a unital \(L\)-algebra \(B'\) with central scalars use the subring of \(M_4(B')\)
\[
 \mathcal T(B')=\left\{
   \begin{pmatrix}
       rI_2 & u & z\\
       0    & b & v\\
       0    & 0 & r
   \end{pmatrix}
  \ \middle|\ r\in L,\quad b,v\in B',\quad u,z\in (B')^2
                         \right\}.                                \tag{3}
\]
Write \(U(u),V(v),Z(z)\) for the corresponding single off-diagonal blocks, with other entries zero.
In particular \(U(u)V(v)=Z(uv)\) and \(V(v)U(u)=0\).
The \(Z\)-block is central and square-zero.

The ring \(\mathcal T(B_0)\) has a computable finite list of generators over \(\mathbb Z\).
Take scalar matrices for \(t,t^{-1}\), middle diagonal blocks for the unit and the free symbols, the two \(U\)-blocks of the standard basis, and \(V(1)\).
Together with the unit these generate the indicated diagonal blocks independently.
Right multiplication of \(U\) and left multiplication of \(V\) by middle blocks, followed by the product above, generate all remaining entries.

Use the explicit finitely presented Kazhdan cover \(\Delta\) of \(\operatorname{EL}_7(\mathcal T(B_0))\) in [Ershov and Jaikin-Zapirain, EJZ10, Theorem 6.9, pp. 39–40](../literature/pdf/EJZ10--arxiv-v2.pdf#page=39).
Here the coefficient ring is \(\mathbb Z\), its basis is \(1\), and the elementary matrix size is \(7\).
Use the indicated generators and relations (E1)–(E6) there.
Writing \(e_{ij}(a)=I+aE_{ij}\), a ring expression in the generators gives a computable word lifting \(e_{ij}(a)\).
Addition uses multiplication within the root subgroup, and products use
\([e_{ih}(a),e_{hj}(b)]=e_{ij}(ab)\) for three distinct indices, with \([x,y]=xyx^{-1}y^{-1}\).

We also have computable words lifting \(z(u)=(1+Z(u))I_7\).
Indeed, for \(i\ne h\),
\[
       [e_{ih}(U(u)),e_{hi}(V(1))]=I+Z(u)E_{ii}.
\]
This follows by multiplication since the reverse block product is zero.
Multiply these words over all \(i\).
The matrices \(z(u)\) are central and additive in \(u\).
Fix words \(a_\alpha,j\) and a product \(a\) in a prescribed order so that
\[
 a_\alpha\ \text{lifts }z((p_\alpha,0)^t),\qquad
 a=\prod_\alpha a_\alpha,\qquad
 j\ \text{lifts }z((0,t^{-1})^t).
\]
Here and below superscript \(t\) on a pair means transpose.
Impose that each \(a_\alpha\) and \(j\) commutes with every generator of \(\Delta\), and impose \(j^2=1\).
We need these explicit relations because a central matrix need not have a central lift.

Adjoin letters \(g_s\) for \(s\in S\), \(d_\alpha\) for \(\alpha\in\mathcal A\) and \(b_0\).
Require each to normalize the image of \(\Delta\).
We describe the finite relators implementing this, including the choices needed to make the construction effective.
For each letter and its inverse, prescribe conjugation of every cover generator lifting \(e_{ih}(x)\) to the word lifting \(e_{ih}(x')\) given by the following rule on the entries of (3).

* For \(g_s\) replace each of the entries in \(u,z,b,v\) by \(q_s^+(\cdot)q_s^-\), keeping \(r\) unchanged.
  For its inverse interchange the two symbols.
* For \(d_\alpha\) multiply both \(u,z\) on the left by the two-by-two diagonal matrix with entries \(1+(t-1)p_\alpha,1\).
  For its inverse use \(t^{-1}\) in place of \(t\).
* For \(b_0\) multiply both \(u,z\) on the left by \(I_2+t^{-1}E_{21}\), and use \(I_2-t^{-1}E_{21}\) for its inverse.
  In the last two rules all other blocks stay unchanged.

These relations are imposed on generators alone.
The indicated substitutions need not be mutually inverse operations on the free ring.
They will be inverse operations on the finite-witness specialization.
Both directions of conjugation ensure normalization in any quotient.

Write the abelian subgroup generated by the \(a_\alpha,j\) additively and put \(h\cdot x=hxh^{-1}\) for conjugation.
In addition to the relators \(R(g_s)\), impose
\[
 \begin{aligned}
 d_\alpha\cdot a_\beta&=
    \begin{cases}2a_\beta&\alpha=\beta,\\ a_\beta&\alpha\ne\beta,\end{cases}
     & b_0\cdot a&=a+j,\\
 g_s\cdot\sum_{\alpha:\,\alpha(ws)=i}a_\alpha
        &=\sum_{\alpha:\,\alpha(w)=i}a_\alpha
     &&(s\in S,\ w,ws\in W,\ i\in A).
 \end{aligned}                                                     \tag{4}
\]
Products of words inside \(W\) use free reduction.
All these data are finite and define \(P\).
In any finite quotient each \(a_\alpha\) has odd order since it is conjugate to its double.
Hence \(a\) and \(a+j\) have odd order, forcing \(j=0\) by commutativity and \(2j=0\).
The same reasoning applies whenever just the image of \(\Delta\) is finite.

### An exact model supplies a sofic quotient

Suppose \(X,c,\sigma\) give an exact model, with \(|X|=m\).
Specialize \(B_0\) onto \(B'=M_m(L)\), using the basis indexed by \(X\).
The images of the \(p_\alpha\) are the diagonal projections onto points with pattern \(\alpha\).
The \(q_s^\pm\) are sent to the permutation matrices of \(\sigma(s)^{\pm1}\).
Take \(y_1,y_2\) to be an \(m\)-cycle matrix and a single coordinate projection.
Conjugation by the cycle gives all coordinate projections, and multiplication by powers of the cycle gives all matrix units.
This proves surjectivity, also when \(m=1\).

Write \(u(2)\) for entrywise evaluation of a matrix at \(t=2\).
Use the central quotient
\[
  \Gamma_X=\operatorname{EL}_7(\mathcal T(B'))/z(J),\qquad
  J=\{(u,v)^t\in (B')^2:u(2)=0,\ v(2)\in M_m(\mathbb Z)\}.
                                                                    \tag{5}
\]
The composite map from \(\Delta\) onto this group sends \(a\) to the class of \(z((I_m,0)^t)\).
The image of \(j\) has order two since the second entry evaluates to \(I_m/2\).

Let \(\Pi\le\operatorname{Sym}(X)\) be the image of the given action.
Let \(M\) consist of triples \((k,f,\pi)\) where \(k\in\mathbb Z^X\), \(f\in L^X\) and \(\pi\in\Pi\).
Let \(\pi\) permute coordinates by transport, so \((\pi k)_x=k_{\pi^{-1}x}\).
Use the group law
\[
   (k,f,\pi)(h,e,\rho)=
       (k+\pi h,\ f t^{\pi h}+\pi e,\ \pi\rho),                    \tag{6}
\]
where the middle expression uses coordinatewise products.
This is the semidirect product of the matrices
\[
           \begin{pmatrix}
              \operatorname{diag}(t^k)&0\\
              \operatorname{diag}(f)&I_m
           \end{pmatrix}
\]
by simultaneous permutation of coordinates.
On (3) apply the permutation first, conjugating the matrix entries of \(u,z,b,v\) by the permutation matrix, then multiply \(u,z\) on the left by the displayed block matrix.
This gives ring automorphisms by the product in (3), in particular by the compatibility with \(U(u)V(v)=Z(uv)\).
The subgroup \(J\) in (5) is preserved in both directions, since the first evaluated coordinate of every element there vanishes.
Thus \(M\) acts on \(\Gamma_X\).

Map \(g_s\) to the given permutation in \(\Pi\), \(d_\alpha\) to the exponent vector of the indicator of pattern \(\alpha\), and \(b_0\) to the shear with \(f\) constantly \(t^{-1}\), using neutral values in all other coordinates.
These are the prescribed substitutions, including their inverses, and all the relators of \(\Lambda\) hold.
For the last identity in (4), the pattern at \(x\) has color \(i\) at \(ws\) precisely when the pattern at \(\sigma(s)x\) has color \(i\) at \(w\).
The other identities follow from the disjoint projections summing to \(I_m\).
This gives a homomorphism
\[
                       P\longrightarrow\Gamma_X\rtimes M
\]
detecting \(j\).

We verify soficity of the target directly.
First, every finite multiplication table in \(\Gamma_X\) embeds in a finite group.
The construction is the matrix version of the [Laurent reduction in C467](Yin_C_A0467_v1.md#finite-local-models-of-the-kernel).
Choose lifts of the finitely many elements.
Test all differences \(x^{-1}y\) and all words \(xyz^{-1}\) required for products, with letters denoting lifts.
Fix \(N\ge1\) containing all Laurent exponents in these matrices minus the identity within \([-N,N]\).
Choose \(d>2N\) and a sufficiently large positive integer \(M_0\), and replace \(L\) by the finite ring
\[
               L'=(\mathbb Z/2^NM_0\mathbb Z)[t]/(t^d-1).
\]
The central block test for a matrix to have the form \(z((u,v)^t)\) consists of vanishing entries and equality of the seven indicated diagonal blocks after subtracting the identity.
Every failed test still fails for large \(M_0\), by the exponent range and the finite list of nonzero coefficient differences.

On \(M_m(L')^2\) use the additive map into
\(M_m(\mathbb Q/M_0\mathbb Z)\oplus M_m(\mathbb Q/\mathbb Z)\)
given in each entry by \(t^i\mapsto 2^i\) in the indicated quotient for \(-N\le i\le N\), with unused cyclic basis vectors sent to zero.
It is well defined since multiplication by \(2^NM_0\) annihilates each specified value.
On the reduced central test matrices its kernel detects exactly membership in \(J\), taking \(M_0\) larger than the absolute values of every tested first-coordinate evaluation.
Quotient the finite elementary group by \(z\) of this additive kernel.
The chosen lifts now give the required injection preserving the specified products.

For the other factor take the following finite subsets \(F_n\) of \(M\).
Allow every \(\pi\), each \(k_x\in[-n,n]\), and each \(f_x\) with exponents in \([-2n,2n]\) and integer coefficients in \([-n,n]\).
For fixed \((a,b,\omega)\in M\), left multiplication preserves these constraints on a fraction \(1-o(1)\) of the set.
Indeed the bounded shifts on the exponent vectors lose \(O(1/n)\).
For each fixed vector, adding \(b t^{\omega k}\) to \(\omega f\) changes only a bounded number of coefficients by bounded amounts, within the permitted exponent range for all large \(n\).
The additional loss is \(O(1/n)\).

For a fixed finite list of elements \((h,g)\) of \(\Gamma_X\rtimes M\) and their required products, take the finite multiplication table of the needed translates in \(\Gamma_X\), including the identity.
If \(u,gu\in F_n\), use the partial action
\[
    (h,g):(u,d')\longmapsto
            \big(gu,\ \theta((gu)^{-1}\cdot h)d'\big)
            \qquad(u\in F_n,\ d'\in D_n),                           \tag{7}
\]
where \(\theta\) embeds the table into a finite group \(D_n\).
For a product \((h,g)(h',g')\) include in the table all instances of
\[
 ((gg'u)^{-1}\cdot h)((g'u)^{-1}\cdot h')
           =(gg'u)^{-1}\cdot\big(h(g\cdot h')\big)
\]
with \(u,g'u,gg'u\in F_n\).
These choices are finite for each \(n\).
Complete the partial bijections arbitrarily to permutations.
Every fixed product holds away from the vanishing boundary by (7), and nonidentity elements move every interior point by the first coordinate or by a nonidentity regular translation in the second.
Increasing the lists proves soficity, the particular case of the amenable-quotient closure recalled in [ES05, p. 3](../literature/pdf/ES05.pdf#page=3).
Restricting to the image of \(P\) gives the first implication in (2).

### Reading a pattern from a sofic quotient

Let a [sofic quotient](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) of \(P\) detect \(j\), using left actions in place of right actions by inversion.
Write \(\Gamma\) for the image of \(\Delta\).
It is infinite by the finite-image argument following (4), and is finitely generated and Kazhdan since these properties pass to quotients.
Choose permutation approximations on \(V_n\), representing each of the finitely many elements in use by fixed words.
All equalities between the words hold outside a set of \(o(|V_n|)\) points, and \(j\) moves all but \(o(|V_n|)\) points.

We detail the finite group calculation needed on components.
For the restriction to \(\Gamma\) use a finite symmetric generating set and the labeled expander decomposition in [AT26, Theorem 2.5, p. 4](../literature/pdf/AT26.pdf#page=4).
Changing the generators on \(o(|V_n|)\) points makes every component an expander with a common positive lower bound on edge expansion, with singletons allowed.
Use \(C(v)\) for the edited component of \(v\).
Apply [BJ26, Lemmas 2.1 and 2.2, pp. 4–6](../literature/pdf/BJ26.pdf#page=4) to the finite lists of central words and normalizers in (4), including their indicated sums and doubles.

Here are the details of this use with more than two normalizers.
Write each conjugate of a generator of \(\Gamma\) by a prescribed normalizer or its inverse as a fixed word in \(\Gamma\).
For its permutation \(\tau\), color \(v\) by \(C(\tau v)\).
Only a vanishing fraction of edited edges crosses colors.
By expansion, outside \(o(|V_n|)\) points every vertex has its component's most frequent color.
Indeed the boundary inequality on the other color classes bounds their total size by twice the number of crossing edges divided by the common expansion bound.
Apply this also to the inverse and retain mutual choices.
The sum of the symmetric differences between transported components and matched components is \(o(|V_n|)\).
The same estimates hold for each of the finite list of normalizers.

With probability tending to one at a uniform vertex, the matched components have relative overlap errors tending to zero, and all fixed central word and conjugation tests have relative errors tending to zero inside the required components.
Choose a common bound \(\delta_n\downarrow0\) for these errors outside components of vanishing total weight, by averaging and discarding the exceptions.
In Lemma 2.1 use a fixed repair factor larger than the sum of the conjugate word lengths for each of the finitely many normalizers, and at least \(2\).
Pass to its subsequence.
The admissible defect there is \(\varepsilon_n\to0\) with \(\delta_n=o(\varepsilon_n)\).

The lemma gives finite groups \(H_C\) of classes of partial permutations almost commuting with the edited generators.
Two admissible maps define the same class if they agree on at least four fifths of the component.
Multiplication uses composition followed by repair on a vanishing fraction of the component.
Each of the central words is admissible, since the generator commutation tests give defect \(O(\delta_n)\).
Their classes commute and obey the stated additive relations within each component, including the sums used as words.
The class of \(j\) has order exactly two by the square and movement tests.
All these assertions are on a family of components of total vertex weight \(1-o(1)\).

For each normalizer \(h\) and matched pair \(C,C'\), Lemma 2.2 pulls back from \(H_{C'}\) to \(H_C\) by the restriction of \(\tau\) to the overlap.
The defect estimate is bounded by the sum of the conjugate word lengths times \((1+o(1))\varepsilon_n\), plus \(O(\delta_n)\).
Thus the single repair factor suffices for every pair in the list.
The repaired pullback is an injective homomorphism and sends the class of \(h\cdot x\) at \(C'\) to the class of \(x\) at \(C\) for every prescribed relation.
The proof of that lemma uses only the individual conjugation tests and overlap for each pair.
In particular for \(v\) uniform and \(\tau\) representing \(h\),
\[
         k_{C(\tau v)}(h\cdot x)=k_{C(v)}(x)
                         \quad\text{with probability }1-o(1),       \tag{8}
\]
where \(k_C(x)\) is the exponent of \(2\) dividing the order of its class in \(H_C\).
Set it to zero on exceptional components.
Only finitely many applications are made, so a common subsequence and common exceptional mass bound suffice.

### Selecting one of the allowed patterns

At a uniform vertex put \(p_\alpha=k_{C(v)}(a_\alpha)\).
At the image under \(d_\alpha^{-1}\), the array has the same distribution.
By (8) and (4), with probability \(1-o(1)\) only \(p_\alpha\) changes, to \(\max(p_\alpha-1,0)\).
Applying this to the event \(p_\alpha<1\) gives
\[
                            \Pr(p_\alpha=1)=o(1).
\]
For \(\beta\ne\alpha\), the event \(p_\alpha<\max(p_\beta,1)\) after the change agrees up to vanishing probability with \(p_\alpha\le\max(p_\beta,1)\) before it.
Consequently
\[
             \Pr\big(p_\alpha=\max(p_\beta,1)\big)=o(1).
\]
Thus ties at a positive maximum have vanishing probability.

In a finite abelian group the exponent of two in the order of a sum is at most the maximum of the exponents and equals it at a unique positive maximum.
Indeed multiplying by the product of the odd parts of the orders and then by \(2^{p-1}\), for maximum \(p>0\), leaves just the unique top term nonzero in the latter case.
This applies in the abelian subgroup generated by our classes in \(H_C\).
It follows that \(\Pr(k_{C(v)}(a)=1)=o(1)\).
If all \(p_\alpha\) are zero, \(a\) has odd order and \(a+j\) has even order with exponent exactly one.
Using \(b_0^{-1}\) in (8) and the equality in law at a uniformly permuted vertex shows that this event too has probability \(o(1)\).

Choose the unique maximizing pattern \(\alpha_v\), arbitrarily on the exceptional set.
With probability \(1-o(1)\), for every subset \(E\subseteq\mathcal A\),
\[
    \alpha_v\in E
       \quad\Longleftrightarrow\quad
     k_{C(v)}\left(\sum_{\alpha\in E}a_\alpha\right)=k_{C(v)}(a).
                                                                    \tag{9}
\]
Here one can evaluate the subset sums directly in \(H_C\).
For \(E=\mathcal A\), summing the relations in the second line of (4) over \(i\) gives \(g_s\cdot a=a\).
Apply (8) and (9) to the two sides of each of those relations.
With \(\sigma_n(s)\) representing \(g_s\), this gives
\[
         \alpha_{\sigma_n(s)v}(w)=\alpha_v(ws)
                    \quad(s\in S,\ w,ws\in W)                      \tag{10}
\]
off a set of vanishing relative size.
Changing variables gives the same assertion for inverse letters.
Starting at \(w=1\) and using (10) successively for prefixes of a word in \(W\) shows that \(c_n(v)=\alpha_v(1)\) realizes \(\alpha_v\) throughout \(W\) with probability tending to one.
The errors add over only finitely many transported exceptional sets.
The relators \(R(g_s)\) already hold up to vanishing errors in the sofic approximation.
The permutations and colors on \(V_n\) therefore give (1) with error tending to zero.
This proves the second implication in (2).

### What the algorithm distinguishes

Assume \(D\) implies soficity for every discrete group, with \(D\) as in the [Task](../tasks/Yin_T_A0007_v1.md#original-question).
In parallel, enumerate finite sets with permutations and colors looking for an \(\epsilon\)-model, and run the [rejection search of C466](Yin_C_A0466_v1.md#effective-compactness-and-radicals) for the word \(j\) and presentation \(P\).
The latter succeeds exactly when no quotient satisfying \(D\) detects \(j\).
No rejection is possible if an exact finite model exists, by (2) and the [Elek–Szabó theorem](../audits/literature/ES05/Yin_U001.md#es05-u001).
If rejection never occurs, some quotient satisfying \(D\) detects \(j\), hence some sofic quotient does by hypothesis and (2) supplies \(\epsilon\)-models.
Stopping at the first success gives a total algorithm, with yes and the model in the first search and no in the second.
Use the size found on yes and one on no for the claimed computable bound.
The rational tolerance matters for totality.
Running the rejection search against exact finite enumeration alone need not terminate on a system with arbitrarily good approximations and no exact finite model.

### The limit of invariant probability tests

A translation-invariant law on allowed colorings is a probability measure on \(A^\Lambda\) invariant under right shifts, concentrated on those \(c\) which satisfy \((c(wx))_{w\in W}\in\mathcal A\) at every \(x\in\Lambda\).
Arbitrarily good models give such a law.
Indeed use the laws of \(w\mapsto c_n(\sigma_n(w)v)\) on \(A^{F(S)}\) for uniform \(v\), and take a diagonal limit on finite windows.
The laws are right invariant.
All fixed consequences of the relators hold at a random vertex with probability tending to one by writing them as products of conjugates and using the union bound.
The limiting law therefore factors through \(\Lambda\) almost surely, by countability.
The allowed patterns have probability one at every translate.

For a free group with \(R=\varnothing\), the converse gives even an exact finite model.
Use the probabilities of the patterns \(\alpha\) at the root and of pairs \((\alpha,\beta)\) at the root and its \(s\)-neighbor, for every \(s\in S\).
For each \(s\) both marginals of this pair law equal the root law.
It is supported on pairs with \(\beta(w)=\alpha(ws)\) whenever both indices are in \(W\).
These finite rational linear constraints, including nonnegativity and total mass one, have a rational solution whenever they have a real one.
For example keep the zero coordinates of a solution fixed and approximate the positive coordinates within the rational affine solution space by Gaussian elimination.
Clear denominators and use the root counts for the numbers of vertices of each pattern.
For each \(s\), split outgoing and incoming vertices by the pair counts and match the corresponding sets bijectively.
The identities (10) now hold everywhere, giving an exact model.

For general presentations we give an obstruction even to using all finite marginal constraints for invariant probability laws.
Adapt [Kun and Thom, KT26, Theorem E and §5.2, p. 15](../literature/pdf/KT26--arxiv-v3.pdf#page=15) with coefficient ring \(D_0=\mathbb F_3[\eta]/(\eta^2)\).
Put
\[
  R_+=D_0[x_1,x_2,x_3],\qquad R_*=D_0[x_1^{\pm1},x_2^{\pm1},x_3^{\pm1}],
  \qquad K=\operatorname{EL}_3(R_*),\quad K_+=\operatorname{EL}_3(R_+),
\]
\[
  G=K\rtimes\operatorname{SL}_3(\mathbb Z),\qquad
                   z_*=(1+\eta x_1^{-1})I_3 .
\]
An integral matrix \(T\) in the second factor acts by \(x^v\mapsto x^{Tv}\) on Laurent monomials, fixing coefficients.
Both elementary groups are finitely generated and Kazhdan by [EJZ10, Theorem 1.1](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1).
The same is true of \(\operatorname{SL}_3(\mathbb Z)=\operatorname{EL}_3(\mathbb Z)\) by elementary integer row reduction.
It follows for \(G\) by first projecting almost invariant vectors onto the \(K\)-fixed space, which is \(G\)-invariant by normality, and then using the quotient's property (T).

The elements \(h\) with \(hK_+h^{-1}\subseteq K_+\) generate \(G\).
They include \(K_+\) and the positive elementary transvections in the second factor, which generate that factor as a group.
Every exponent vector in \(\mathbb Z^3\) is the image of a nonnegative vector by a determinant-one integral matrix, by the Euclidean algorithm.
Thus the conjugates of \(K_+\) generate \(K\), by addition of monomials in elementary entries.
Moreover \(G\) is residually finite.
Reduce exponent vectors and the acting matrices modulo \(m\), using the finite coefficient ring \(D_0\) in the group algebra of \((\mathbb Z/m\mathbb Z)^3\).
A nonzero entry difference in either factor survives for sufficiently large \(m\), since distinct monomial exponents on a given finite support remain distinct.

The scalar unit \(u=1+\eta x_1^{-1}\) has order three.
The diagonal with entries \(u,u^{-1}\) in two positions lies in the elementary group by
\[
  e_{12}(u)e_{21}(-u^{-1})e_{12}(u)
  e_{12}(-1)e_{21}(1)e_{12}(-1)=\operatorname{diag}(u,u^{-1},1).
\]
Using positions \(1,3\) and \(2,3\) gives \(\operatorname{diag}(u,u,u^{-2})=z_*\in K\).
It centralizes \(K_+\) and generates a group disjoint from \(K_+\) except for the identity, by its negative exponent.

Take a finite marking of \(G\) containing generators of \(K_+\) and \(z_*\).
On \(G\) impose the rule, with colors in \(\mathbb Z/3\mathbb Z\),
\[
          c(hx)=c(x)\text{ for each chosen generator }h\text{ of }K_+,
               \qquad c(z_*x)=c(x)+1.                              \tag{11}
\]
There is a right-shift invariant probability law.
Choose a representative in each right coset of \(K_+\times\langle z_*\rangle\), give the representatives independent uniform colors and extend by (11).
Right translation permutes cosets and adds fixed offsets to those independent colors, preserving the law.

Suppose finite models satisfy (11) up to vanishing errors and asymptotically satisfy every relator of \(G\) on this marking.
Take their products with finite regular quotient actions of \(G\) separating increasing balls, leaving colors dependent only on the first coordinate.
This makes a sofic approximation of \(G\), since nonidentity words eventually move every point in the added factor.
It restricts to a sofic approximation of \(K_+\).
Both approximations admit the required expander decompositions by [AT26, Theorem 2.5](../literature/pdf/AT26.pdf#page=4).
Along a nonprincipal ultrafilter, [KT26, Proposition 3.1, pp. 5–7](../literature/pdf/KT26--arxiv-v3.pdf#page=5) now says that the algebra of bounded diagonal functions fixed by \(K_+\) is normalized by \(G\).
Here sequences are identified modulo vanishing normalized \(L^2\) distance along the ultrafilter.
Consequently every conjugate of \(K_+\) fixes that algebra pointwise.
In particular \(z_*\) fixes it, since those conjugates generate \(K\).
The three color indicators belong to the algebra, yet the permutation for \(z_*\) cycles them by (11).
Each has limiting mass \(1/3\), so they are distinct.
This is a contradiction.

Finally, enumerate the actual relators of the marked group \(G\), which is possible by matrix multiplication.
If every finite prefix admitted arbitrarily good models, using the first \(n\) relators and error less than \(1/n\) would give the forbidden sequence.
Some finite prefix therefore suffices for the obstruction.
For the group presented by that prefix, pull back the invariant law through the surjection onto \(G\).
This gives conclusion 3 for a finite presentation.
In particular, linear constraints consisting only of consistency, invariance and support on the allowed colorings cannot supply the needed rejection in general.
This example gives no impossibility assertion for more powerful algorithms.

### When the displacements of a subgroup test suffice

Fix the data of conclusion 4 and its proposed bound \(k\).
Use \(k\) formal letters \(d_1,\ldots,d_k\) and their inverses, and set \(L_0=\max(\{1\}\cup\{|w|:w\in U\})\).
Try the finitely many subsets \(E\) of the ball of radius \(L_0\) on these letters.
For each use the presentation \(\Lambda_E=\langle d_1,\ldots,d_k\mid E\rangle\).

The colors specify one formal displacement for each \(b\in B^{\pm1}\), together with a mark from \(2|U|+1\) possibilities.
At the root follow the indicated displacement for \(b\).
Require the displacement for \(b^{-1}\) there to be the formal inverse.
Do this for every signed letter.
For each \(w\in U\), follow its letters from right to left, using the current color at each step.
Write \(u_w\) for the resulting freely reduced displacement word in product order.
Require \(\{w\in U:u_w\in E\}\) to be an allowed subset.
If \(u_w\notin E\), also require that the mark at its endpoint differ from the root mark.
All these checks read only the ball of radius \(L_0\), hence are rules of the form (1).

In a perfect model as in conclusion 4, list the displacements, padding with identities if necessary.
Take \(E\) to consist of the words in the ball evaluating to the identity in \(D\).
The left action of \(D\) on that very set supplies the global permutations of the displacement letters.
By the hypothesis on tested loops, membership in \(E\) is equivalent to fixing the point for the tested word.
Join every point to its distinct images under the tested words.
This graph has degree at most \(2|U|\), since each word is a permutation.
A greedy proper coloring supplies the marks.
The selected instance now has an exact model.

Conversely, an \(\epsilon\)-model for one of the instances gives maps on its vertices by following each signed generator's chosen step.
For each \(b\in B\) the resulting map is injective on the set of good roots, since the prescribed reverse step returns to the starting point.
Extend that restriction to a permutation.
Its inverse agrees with the prescribed reverse step on the image of the good roots.
Thus each signed step changes on fewer than \(\epsilon|X|\) vertices.
Following the corrected permutations, a union bound over the successive prefixes of the tested paths gives a total exceptional fraction strictly less than
\[
                         \epsilon\left(1+\sum_{w\in U}|w|\right).
\]
The term one accounts for bad roots.
Outside this set a tested path with \(u_w\in E\) closes because the corresponding relator holds at the root.
Every other tested path changes the mark.
Hence the original test passes at every such point.

Take \(\epsilon=\delta/(1+\sum_{w\in U}|w|)\).
An algorithm as in conclusion 2 on the finite list of instances, accepting when at least one accepts, would distinguish the promised cases.
This proves conclusion 4.
A finite family of challenges with a rational distribution and a gap in mean rejection works by requiring simultaneous passage of all positive-weight challenges, since their mean rejection is at most the probability of failing at least one.

The requirement of a common action is substantial.
Assigning distinct colors to nearby vertices and using color differences in a finite group makes products telescope, but the differences need not act on the vertices by the required steps.
For example, color a directed six-cycle alternately by the two elements of \(\mathbb Z/2\mathbb Z\).
Every forward difference is the nonzero element.
No action of that group realizes these steps, since its generator must square to the identity.
In particular an unconstrained list of labels with the correct products gives no completeness argument.
Bounding the size of \(D\) itself would be much stronger.
Each \(D\)-orbit is closed under all the chosen steps, so a perfect model would restrict to one of size at most \(|D|\).

### Sources and open step

The search of 13 December 2026 UTC covered undecidability for sofic approximations, subgroup tests, rigidity of Kazhdan centralizers, invariant coloring rules and finite group actions realizing labeled graph steps.
The [subgroup tests in BCLV24, arXiv v1, Definition 7.1 and Theorems 7.3–7.4, pp. 38–39](../literature/pdf/BCLV24.pdf#page=38) motivate the last conclusion.
They use point stabilizers and do not give the displacement bound used here.
The conditional implication above does not rely on the game reduction.
I did not find a proof of the required bound or a general algorithm for the colored promise problem in the sources checked.
The free-group matching argument and (11) distinguish the reach of invariant-law tests without resolving that problem.
One must still prove an appropriate impossibility of approximation or find a different way to force the point stabilizers.

I accept the statements of EJZ10 Theorems 1.1 and 6.9, AT26 Theorem 2.5, BJ26 Lemmas 2.1 and 2.2, and KT26 Proposition 3.1 at the cited scopes.
I checked the statements and their parameters, including the integer-coefficient presentation in EJZ10 and the component matching and transport arguments in BJ26.
The dual-number variant above supplies its own ring and group checks in the argument of KT26 §5.2.
I did not independently verify all the source proofs.
The determinant implication for sofic groups is used at the scope of the existing ES05 inspection.

## Current assessment

[Selected decision](#decision-reviewed-local-coloring)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T20:45 |
| status | open |
| reason | The finite presentation, extraction of local patterns, invariant-law obstruction and conditional displacement argument await mathematical review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both implications for local coloring rules, the algorithm conditional on A0007, the invariant-law obstruction and the sufficient condition involving displacements. |
| argument | [Argument](#argument) | Kazhdan cover and central quotient, finite witnesses, comparison of orders, both algorithmic reductions and the dual-number example. |
| dependency | [EJZ10](../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) | Theorem 6.9 for the finite Kazhdan cover with elementary matrix size seven. |
| dependency | [EJZ10, Theorem 1.1](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Kazhdan property for the elementary groups in the dual-number example. |
| dependency | [AT26](../literature/pdf/AT26.pdf#page=4) | Theorem 2.5 for the restrictions to the Kazhdan image and to the two Kazhdan groups in the invariant-law test. |
| dependency | [BJ26](../literature/pdf/BJ26.pdf#page=4) | Lemmas 2.1 and 2.2 for finite groups on expanding components and pullback under normalizers. |
| dependency | [KT26](../literature/pdf/KT26--arxiv-v3.pdf#page=5) | Proposition 3.1 for the diagonal algebra of an infranormal subgroup in a sofic representation. |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Uniform enumeration of the determinant radical. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | The integral determinant bound for sofic quotients, with zero singular values omitted. |
| support | [C467](Yin_C_A0467_v1.md#finite-local-models-of-the-kernel) | Central quotient and local finite reduction over a Laurent polynomial ring, adapted here to matrix blocks. |
| support | [ES05 closure](../literature/pdf/ES05.pdf#page=3) | Closure under extensions with amenable quotient, proved directly in the particular construction. |
| support | [KT26 examples](../literature/pdf/KT26--arxiv-v3.pdf#page=15) | Theorem E and §5.2 for the mechanism of the Laurent polynomial example. |
| support | [BCLV24](../literature/pdf/BCLV24.pdf#page=38) | Definition 7.1 and Theorems 7.3–7.4 for comparison of the promise and the missing displacement hypothesis only. |

### Decision reviewed-local-coloring

| Field | Value |
| --- | --- |
| date | 2026-12-13T21:02 |
| status | proved |
| reason | The finite Kazhdan cover and the central quotient give the first implication. The orders of the images of the central elements yield the required limiting pattern choices. The two computational statements have different hypotheses and the invariant law alone is insufficient. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both implications for local coloring rules, the algorithm conditional on A0007, the invariant-law obstruction and the sufficient condition involving displacements. |
| argument | [Argument](#argument) | Kazhdan cover and central quotient, finite witnesses, comparison of orders, both algorithmic reductions and the dual-number example. |
| dependency | [EJZ10](../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) | Theorem 6.9 for the finite Kazhdan cover with elementary matrix size seven. |
| dependency | [EJZ10, Theorem 1.1](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Kazhdan property for the elementary groups in the dual-number example. |
| dependency | [AT26](../literature/pdf/AT26.pdf#page=4) | Theorem 2.5 for the restrictions to the Kazhdan image and to the two Kazhdan groups in the invariant-law test. |
| dependency | [BJ26](../literature/pdf/BJ26.pdf#page=4) | Lemmas 2.1 and 2.2 for finite groups on expanding components and pullback under normalizers. |
| dependency | [KT26](../literature/pdf/KT26--arxiv-v3.pdf#page=5) | Proposition 3.1 for the diagonal algebra of an infranormal subgroup in a sofic representation. |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Uniform enumeration of the determinant radical. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | The integral determinant bound for sofic quotients, with zero singular values omitted. |
| support | [C467](Yin_C_A0467_v1.md#finite-local-models-of-the-kernel) | Central quotient and local finite reduction over a Laurent polynomial ring, adapted here to matrix blocks. |
| support | [ES05 closure](../literature/pdf/ES05.pdf#page=3) | Closure under extensions with amenable quotient, proved directly in the particular construction. |
| support | [KT26 examples](../literature/pdf/KT26--arxiv-v3.pdf#page=15) | Theorem E and §5.2 for the mechanism of the Laurent polynomial example. |
| support | [BCLV24](../literature/pdf/BCLV24.pdf#page=38) | Definition 7.1 and Theorems 7.3–7.4 for comparison of the promise and the missing displacement hypothesis only. |
| review | [Independent finding R434](../audits/reviews/Yin_R_A0434_v1.md#finding) | Whole proof including the cover, finite model extension, component laws, invariant probability example and conditional displacement criterion. |
