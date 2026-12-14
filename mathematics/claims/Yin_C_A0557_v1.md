---
author: Yin
---

# A coloring construction with integral ranks on the powers of a torsion-free subgroup

The main agent for Yin developed this argument on 14 December 2026 UTC for [S29](../strategies/Yin_S_A0029.md#mechanism) in [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract).
In [C554](Yin_C_A0554_v1.md#specialization-on-a-finite-coloring-model) a matrix algebra of unbounded dimension occurred in a representation of a diagonal group.
Instead we use one three-dimensional action and let the number of copies depend on the coloring.
We compare central elements in different Kazhdan subgroups by the [comparison of C556](Yin_C_A0556_v1.md#statement).
This allows us to implement the changes of coordinates by a graph of groups.

## Statement

Take a finite presentation \(\langle S\mid R\rangle\), a nonempty finite alphabet \(A\), the ball \(W\) of radius \(l\ge1\) in \(F(S)\) and a list of allowed patterns \(\mathcal A\subseteq A^W\), as in [C553](Yin_C_A0553_v1.md#statement).
There is a uniform algorithm producing a finitely generated recursively presented group \(P\) and a word \(w_*\) with the following properties.

1. If \(w_*\) survives in a sofic quotient, there are finite coloring models of arbitrarily small error.
   In detail, for every \(\epsilon>0\) there are a finite nonempty set \(Y\), permutations giving an action \(\sigma:F(S)\to{\rm Sym}(Y)\) and a coloring \(c:Y\to A\) such that at more than a fraction \(1-\epsilon\) of the points \(y\),
   \[
        \sigma(r)y=y\ (r\in R),\qquad
                   (c(\sigma(w)y))_{w\in W}\in\mathcal A .           \tag{1}
   \]
2. Suppose there is an exact finite model with (1) at every point, whose permutations factor through a marked quotient \(\Lambda\) of \(\langle S\mid R\rangle\).
   Suppose \(\Lambda\) is residually finite and has a normal torsion-free subgroup \(\Lambda'\) of finite index \(b\).
   Assume that the direct product of every positive finite power of \(\Lambda'\) with every positive finite power of
   \[
          L'=\ker({\rm EL}_3(\mathbb Z)\to{\rm GL}_3(\mathbb F_3))
   \]
   satisfies complex strong Atiyah.
   Then \(w_*\) survives with infinite order in a sofic quotient of \(P\) with a normal torsion-free subgroup of index at most
   \[
                       b\,|{\rm GL}_3(\mathbb F_3)|                 \tag{2}
   \]
   **all of whose positive finite direct powers satisfy complex strong Atiyah**.
   The hypotheses hold with \(b\le |{\rm GL}_3(\mathbb F_3)|\) for the group in [C555, (3)](Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case).

Complex strong Atiyah on a torsion-free group means that all finite rectangular matrices over its complex group ring have integral rank in the regular representation, using the sum of the group traces on the diagonal.
All actions on sets are left actions.
The algorithm only needs the finite input data.
It does not need a bound for the size of the model.

## Argument

### Heisenberg groups with several central coordinates

Write \(L={\rm EL}_3(\mathbb Z)\).
For an additive abelian group \(D\) define
\[
  N(D)=\{(u,v,z):u\in D^3\text{ a row},\ v\in\mathbb Z^3
                     \text{ a column},\ z\in D\},
\]
with product
\[
   (u,v,z)(u',v',z')=(u+u',v+v',z+z'+uv').
\]
Here \(uv'\) uses the integer action on \(D\).
Bilinearity gives associativity, and the inverse is \((-u,-v,-z+uv)\).
Let
\[
      B(D)=N(D)\rtimes L,\qquad
             h\cdot(u,v,z)=(uh^{-1},hv,z).
\]
Write \(U_i(d),V_i(n),Z(d)\) for single coordinates in these blocks.
Then \(Z(D)\) is central and \([U_i(d),V_i(1)]=Z(d)\), with \([x,y]=xyx^{-1}y^{-1}\).
Every additive map \(D\to D'\) induces a homomorphism fixing \(L\) and the \(V_i\) and applying the map to \(u,z\).
In particular these formulas identify the subgroup \(B(D_0)\) for \(D_0\le D\).

When \(D\) is free abelian of finite rank, \(B(D)\) is finitely generated and has property (T).
Indeed the elementary matrices with unit entries, the \(V_i(1)\) and \(U_i(d)\) for a basis of \(D\) generate it.
The group \(L\) has property (T) by [EJZ10, arXiv v2, Theorem 1.1](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1).
In a unitary representation of \(B(D)\) take a sequence of almost invariant unit vectors.
Their distances to the \(L\)-invariant subspace tend to zero by property (T) applied to its orthogonal complement.
For each two-coordinate plane in the \(V\)-block or in the row belonging to one basis element of \(D\), their distances to the subspace fixed by that plane also tend to zero.
Indeed the two-coordinate elementary subgroup is \({\rm SL}_2(\mathbb Z)\) by the Euclidean algorithm.
It acts on the plane by the standard or contragredient representation, equivalent by the invariant integral area form.
Use [Shalom, Sha99, Theorem 2.1, p. 152](../literature/pdf/Sha99.pdf#page=9) on the orthogonal complement of the plane-fixed subspace, which is invariant under the semidirect product since the plane is normal there.
If the distances did not tend to zero, normalized complementary projections on a subsequence would contradict that theorem.

The displacements therefore tend to zero uniformly over each of these finitely many plane subgroups and over \(L\).
The commutator formula gives the same conclusion for each central coordinate.
Each element is a product of boundedly many elements from these subgroups, with the bound depending only on the rank of \(D\).
Thus the displacements tend to zero uniformly over \(B(D)\).
For a vector with all displacements less than \(1/2\), the closed convex hull of its orbit has a nonzero invariant vector, its unique point of least norm.
This proves the assertion, including the case \(D=0\).

### The relations and the transfer of orders

Take \(D_0\) free abelian on \(j\) and \(a_\alpha\) for \(\alpha\in\mathcal A\), and set \(a=\sum_\alpha a_\alpha\).
Start with \(B(D_0)\) on the finite generating set just described.
Its relators can be enumerated by evaluating all words in integer coordinates.
Adjoin \(x\) commuting with the generators of \(B(\mathbb Z\,2j)\) and put
\[
                           w_*=[x,Z(j)] .
\]
Adjoin \(g_s\) for \(s\in S\), \(b_0\) and \(d_\alpha\) for \(\alpha\in\mathcal A\).
Each of these last letters fixes \(L\) and the \(V\)-block by conjugation.
Impose \(R((g_s))\).
For a letter \(h\) and a pair \(z,z'\) in the following table impose
\[
       hU_i(z)h^{-1}=U_i(z')\quad(1\le i\le3),\qquad
                           hZ(z)h^{-1}=Z(z').
                                                                    \tag{3}
\]
The complete table is
\[
\begin{array}{c|c|c}
 h&z&z'\\ \hline
 g_s,\ b_0,\ d_\alpha&j&j\\
 d_\alpha &a_\beta& 2a_\beta\ \text{if }\alpha=\beta,
                                \quad a_\beta\ \text{otherwise}\\
 b_0 & a & a+j\\
 g_s &\displaystyle\sum_{\alpha:\alpha(ws)=i}a_\alpha&
                      \displaystyle\sum_{\alpha:\alpha(w)=i}a_\alpha
\end{array}
\]
where the last row runs over \(s\in S,\ w,ws\in W,\ i\in A\).
This finishes the recursive presentation.
If the list of patterns is empty we may simply use a trivial group and trivial word, since there is no exact nonempty model.

Let \(\Delta\) be the image of \(B(D_0)\) in a sofic quotient detecting \(w_*\).
For \(z\in D_0\) write \(\Delta_z\le\Delta\) for the image of \(B(\mathbb Z z)\).
They all have property (T) by the preceding argument and passage to quotients.
Each row in (3) gives an isomorphism by conjugation from \(\Delta_z\) onto \(\Delta_{z'}\), since the displayed generators and the common \(L,V\) map onto the indicated generators.
There is no need to normalize \(\Delta\).

Apply [C556](Yin_C_A0556_v1.md#statement) simultaneously to these finitely many inclusions and isomorphisms and to \(\Delta_{2j}\le\Delta\).
In its notation, write \(k_v(z)\) for the exponent of two in the order of the class of \(Z(z)\) on the \(\Delta\)-component of the vertex \(v\).
If the image is finite use its actual order.
At a uniform vertex of the sofic approximation and with \(\tau_h\) the permutation of \(h\), we have with probability \(1-o(1)\)
\[
                    k_{\tau_h v}(z')=k_v(z)                         \tag{4}
\]
for each listed row.
Indeed pass from \(\Delta\) to \(\Delta_z\), transport by \(h\) and pass from \(\Delta_{z'}\) back to \(\Delta\).
All errors still tend to zero because there are only finitely many tests and the image of a uniform vertex is uniform.
Also \(x\) centralizes \(\Delta_{2j}\) and fails to commute with \(Z(j)\).
Consequently \(Y=\{v:k_v(j)>0\}\) has relative size at least \(1/2-o(1)\).

For clarity, these are all the transport tests needed in the [color extraction of C553](Yin_C_A0553_v1.md#comparing-the-orders-and-recovering-the-coloring).
Write \(q=k_v(j)\), \(p_\alpha=k_v(a_\alpha)\).
Under inverse transport by \(d_\alpha\), (4) and the order of a double replace \(p_\alpha\) by \(\max(p_\alpha-1,0)\), leaving \(q\) and all the other exponents unchanged up to vanishing error.
With \(M=\max(1,q)\) or \(\max(1,p_\beta)\), \(\beta\ne\alpha\), comparing the probabilities of \(p_\alpha<M\) gives \(\Pr[p_\alpha=M]=o(1)\).
A unique positive largest exponent of commuting elements is the exponent of their sum, by killing all odd parts and multiplying by two to the power one less than that exponent.
Thus the event \(k_v(a)=q>0\) has vanishing probability.
The same is true of \(k_v(a+j)=q>0\) by (4) for \(b_0\).
It follows that on \(Y\), except at a fraction tending to zero, the largest \(p_\alpha\) is unique and exceeds \(q\).
Denote its index by \(\alpha_v\), choosing arbitrarily on the exceptional set.

For any subset of the patterns the exponent of its sum equals the maximum exactly when it contains \(\alpha_v\) at these good vertices.
For each \(s\), (4) preserves membership in \(Y\) up to vanishing error.
It also preserves the maximum up to vanishing error, since \(g_s\) sends \(a\) to \(a\) by summing (3) at \(w=1\) over the colors.
For this last transport, (3) for the \(U_i\) as well as for \(Z\) adds to the corresponding relation for \(a\), so include this derived pair among the tests.
The color sums in (4) now give
\(\alpha_{\tau_{g_s}v}(w)=\alpha_v(ws)\)
for \(w,ws\in W\) outside a set of vanishing relative size in \(Y\).
Complete the restrictions of the permutations to bijections of \(Y\), changing only a vanishing fraction there, and use \(c(v)=\alpha_v(1)\).
Following each of the finitely many word paths, with the inverse-letter equation obtained by changing the vertex, gives (1) with error tending to zero as in C553.
This proves part 1.

### The group for an exact finite coloring

Let \(X\) be the finite set of an exact model as in part 2 and \(\Pi\) its permutation image.
Write \(\mathbb Z[1/2]\) for the dyadic rationals and take
\[
  D=(\mathbb Z[1/2]^X)^2,\quad D_*=(2\mathbb Z^X)^2,
  \qquad B=B(D),\quad B_*=B(D_*).
\]
For each pattern let \(p_\alpha\in\mathbb Z^X\) be the indicator of the points with that pattern, and let \(\mathbf 1\) be the constant function of value one.
Use the homomorphism \(D_0\to D\) taking
\[
       a_\alpha\longmapsto(p_\alpha,0),\qquad
       a\longmapsto(\mathbf 1,0),\qquad
       j\longmapsto(0,\mathbf 1).
\]
In particular \(2j\) maps into \(D_*\) but \(j\) does not.

Let \(T\) be the list of the \(d_\alpha\) and \(b_0\), and let
\[
          P_0=\Lambda * F(T).
\]
Act on \(D\) by the given permutations in both coordinates, by doubling just the first-coordinate entries on the indicated pattern for \(d_\alpha\), and by \((r,f)\mapsto(r,f+r)\) for \(b_0\).
These are automorphisms and so act also on \(B\).
Taking the marking of \(\Lambda\) for the \(g_s\) gives (3).
For the last row of the table, a point with color \(i\) at \(ws\) moves under \(s\) to a point with color \(i\) at \(w\).
Write
\[
      \Gamma=B\rtimes P_0,\qquad
      J=\langle\Gamma,x\mid x e x^{-1}=e\ (e\in B_*)\rangle .
                                                                    \tag{5}
\]
The indicated map of \(B(D_0)\), the letters already assigned and \(x\) give a homomorphism \(P\to J\).
The image of \(Z(j)\) lies outside \(B_*\).
Thus every positive power of \(w_*\) is reduced with stable letters in (5), and \(w_*\) has infinite order there by [HNN normal form](Yin_C_A0377_v3.md#normal-form-source).

### Soficity of the group with the extra letter

We give the finite models because an arbitrary HNN extension over a nonamenable group is not covered by the usual amenable-edge argument.
There is an isomorphism
\[
         J\simeq F(\Gamma/B_*)\rtimes\Gamma                         \tag{6}
\]
with \(\Gamma\) acting on the free basis by left translation.
It maps \(x\) to the basis letter at \(B_*\).
Conversely send the basis letter for \(\gamma B_*\) to \(\gamma x\gamma^{-1}\), which is well defined by (5) and respects this action.
These maps are inverse on generators.

Let \(M\) be the image of \(P_0\) on \(D\), and \(K\) the kernel of this action.
The group \(M\) is amenable.
Indeed it lies in the semidirect product by \(\Pi\) of the following triangular groups, one per element of \(X\), with \(\Pi\) permuting the copies.
\[
          \left\{\begin{pmatrix}2^a&0\\ b&1\end{pmatrix}:
                       a\in\mathbb Z,\ b\in\mathbb Z[1/2]\right\}.
\]
More explicitly, a left Følner sequence for the full semidirect product takes all permutations, exponents in \([-n,n]^X\) and entries \(b\in2^{-2n}\mathbb Z\cap[-2^{2n},2^{2n}]\) at every position.
A fixed left multiplier permutes and translates the exponents by a bounded amount and adds a fixed dyadic number times \(2^a\) to each permuted lower entry.
These translations preserve the mesh eventually, and their size is \(O(2^n)\).
The proportion lost tends to zero.
For a finite test in the subgroup, partition the large finite set by right cosets of the subgroup and take a piece with at most the average sum of relative losses, then translate that piece into the subgroup.

The kernel of \(J\to M\) in (6) is
\[
                 F(\Gamma/B_*)\rtimes(B\times K).                 \tag{7}
\]
Here \(K\) acts trivially on \(B\).
For each \(m\in M\) choose a lift \(t_m\in P_0\).
In \(\Gamma/B_*\) the points over \(m\) identify with
\[
                         B/m(B_*)\ \times K
\]
by sending \((b,k)t_m B_*\) to \((b\,m(B_*),k)\).
The action of \(B\times K\) is ordinary left translation on these two coordinates.

For \(n\ge0\) put \(D_n=(2^{-n}\mathbb Z^X)^2\) and \(B_n=B(D_n)\).
They exhaust \(D\) and \(B\), respectively.
Each \(m(D_*)\) is contained in \(D_n\) with finite index for all sufficiently large \(n\).
Indeed an invertible dyadic matrix and its inverse send a full lattice to a lattice between two fixed dyadic rescalings.
Then \(m(B_*)\) has finite index in \(B_n\), since the common \(L,V\) coordinates can be removed on the right, and the remaining additive \(U,Z\) coordinates have finite index.
The groups \(B_n\) are residually finite.
Use a basis of \(D_n\), reduce the coordinates and the integer matrices of \(L\) modulo arbitrarily large integers, and use the same multiplication formulas.

Also \(P_0\), hence \(K\), is residually finite.
Free groups have the finite separating permutations of [C555](Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case).
For a nonempty reduced word in a free product of residually finite groups, choose finite quotients of the factors retaining all its nontrivial syllables.
On a path with distinct vertices for successive steps in the order of application, prescribe the two vertices of each step in a separate regular orbit of the corresponding finite factor so that the syllable carries the first to the second.
For each factor these prescriptions are disjoint since successive syllables are in different factors.
Add fresh vertices for the rest of each orbit and let the factor fix all unused vertices.
The universal property gives a finite permutation image separating the word.

Consider a finite multiplication table in (7).
Use the finitely many \(m\)'s needed for all the free words and their indicated translates.
Take \(n\) large enough for the finite-index inclusions just proved, for all tested \(B\)-elements and for representatives of all required cosets in these orbits.
Use the finite \(B_n\)-sets \(B_n/m(B_*)\) separately, with the corresponding actions in a common finite quotient of \(B_n\).
Include additional finite quotient coordinates separating the required \(B_n\)-elements.
For the \(K\)-coordinates use one finite quotient of \(K\) distinguishing the necessary elements and site coordinates.
The product of these finite groups acts on a disjoint union of finite sets of pairs, preserving all the tested equalities, inequalities and translations of sites.
Replace the finitely many basis letters by their corresponding sites there.
This preserves the products and distinctions of the indicated free words because distinct tested basis letters remain distinct, including their required translates.
The resulting semidirect product of a free group on a finite set by a finite group admits a finite quotient separating the table, even when the action has a kernel.
Indeed take a finite-index normal subgroup in the free group separating its required words and intersect its images under the finite group to make it invariant.
Thus (7) has local embeddings into finite groups.

The section argument for a normal group with local embeddings into finite groups and amenable quotient gives soficity of \(J\).
For precision, take a section \(s:M\to J\) and a large finite Følner set \(E\subset M\).
For each tested \(y\in J\) use the partial permutation
\[
             (m,h)\longmapsto
           (\bar y m,\theta(s(\bar y m)^{-1}y s(m))h)
\]
on \(E\) times a finite group whenever \(\bar y m\in E\), where the bar denotes projection.
Use one local embedding \(\theta\) for all these kernel entries and the products needed for the finite tests.
The section terms cancel on common domains and nonidentity elements move every interior point by the quotient or the second coordinate.
Arbitrary completions give the sofic tests, as in [C554](Yin_C_A0554_v1.md#a-sofic-group-with-a-commuting-letter).

### The subgroup of bounded index

Let \(B'(D')=N(D')\rtimes L'\) for any additive group \(D'\) occurring here.
Write
\[
  V=B\rtimes\Lambda,\qquad V'=B'(D)\rtimes\Lambda',\qquad
  J'=\ker\big(J\to (L/L')\times(\Lambda/\Lambda')\big),
\]
where the map is projection on \(V\) and kills every letter of \(T\cup\{x\}\).
It is a homomorphism since the additional letters act on their domains without changing the \(L\)-coordinate.
Its index is at most (2).
We verify torsion-freeness of \(J'\).
Indeed \(N(D)\) is torsion-free by projection to the two additive coordinates \(u,v\) and then inspection of \(z\).
The group \(L'\) is torsion-free by the [level-three calculation in C554](Yin_C_A0554_v1.md#the-index-contributed-by-the-triangular-part).
In \(P_0\) each finite order element is conjugate into a factor by the reduced powers of cyclically reduced words.
Thus the kernel of \(P_0\to\Lambda/\Lambda'\) is torsion-free, by the hypothesis on \(\Lambda'\).
The kernel in \(\Gamma\) is therefore torsion-free, and (6) adds only a free kernel.

Here is a precise graph of groups for \(J'\).
First \(J\) has one vertex \(V\) with loop letters \(h\) in \(T\cup\{x\}\).
For \(h\in T\) the two incident subgroups are \(E_h=B\) with automorphism the specified action, and \(E_x=B_*\) with the identity automorphism.
This follows from (5), since adjoining \(T\) with the prescribed conjugations on \(B\) gives the semidirect product with \(\Lambda*F(T)\) by the defining presentations.
For a transversal \(r\in\Lambda\) of \(\Lambda/\Lambda'\) use one vertex \(V'\) and letters
\[
                         r h r^{-1}.
\]
Each has incident subgroup \(E_h\cap V'\) on both sides, with the corresponding conjugated automorphism.
Indeed \(\Lambda\) preserves \(B\) and \(B_*\), and the action of \(h\) on \(E_h\) preserves its \(L\)-coordinate.
This gives a homomorphism from the indicated graph group to \(J'\).
It is onto by moving the coset representatives of \(V/V'\) to the right in any word.
Represent them by a product of an \(L\)-letter and a transversal \(r\).
The \(L\)-letter commutes with the added letters and with \(r\), so the conjugates used above suffice, and the final representative for a word in \(J'\) is trivial.

For injectivity, a pinch in the original HNN presentation occurring between two successive expanded letters with opposite signs of the same \(h\) requires
\[
                         r^{-1}v r'\in E_h,\qquad v\in V'.
\]
Projecting to \(\Lambda/\Lambda'\) forces \(r=r'\).
As \(r\) preserves \(E_h\), we have \(v\in V'\cap E_h\), already a pinch in the new presentation.
Thus a reduced word with any stable letters stays reduced.
For the multiple-letter form one can also apply the [single HNN normal form](Yin_C_A0377_v3.md#normal-form-source) successively.
Induct on the number of types of letters.
Between successive uses of the last type any reduced subword with earlier letters is outside the vertex group by induction, so cannot form a new pinch.
This proves the graph description.

### Integral ranks of the vertex powers

For the fixed finite \(X\) regard \(D\) as a subgroup of \(\mathbb Q^{2|X|}\).
On the block sizes \(2|X|,3,1\) represent \(N(D)\) by the upper unitriangular matrices with off-diagonal blocks \(u,v,z\) in positions \(12,23,13\), respectively.
The action of \(L'\times\Lambda'\) on these blocks is by block diagonal conjugation.
Its first block is the pair of permutation representations of \(\Lambda'\), its second the natural three-dimensional representation of \(L'\), and its third the trivial representation.
For each finite power take the direct sum of these representations, with one triple of blocks for each factor.
The kernel \(N(D)^l\) is detected faithfully, and the diagonal blocks are rational.
The base \((L'\times\Lambda')^l\) is residually finite, hence sofic by its finite regular actions, and satisfies complex strong Atiyah by hypothesis.
All diagonal factors have finite image or dimension at most three.
Thus the [unipotent extension theorem of C428](Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) applies in each power to give complex strong Atiyah for \((V')^l\).
In particular no fixed bound on the number of coloring sites has entered the representation hypothesis.

### Passing through the loops with direct factors

We use [C417, parts 2 and 3](Yin_C_A0417_v1.md#conclusions) with its equality of filtrations in the rank closures of the complex group rings.
This equality is transitive, by taking the maximizing projections for the same input outside the union of the two null sets of parameters.
It holds for every finite-index inclusion, by (6) of C417 with the core of the smaller subgroup as normal subgroup and finite quotient.

Let \(W_0\) be any countable sofic group.
The filtrations are equal for
\[
                    B'(D)\times W_0\ \le\ V'\times W_0 .           \tag{8}
\]
Indeed the kernel \(\Lambda_1\) of \(\Lambda'\to\Pi\) acts trivially on \(B'(D)\).
Pass first to the direct product with \(\Lambda_1\) using [C459, (2)](Yin_C_A0459_v1.md#statement) with trivial amenable subgroup of \(\Lambda_1\).
Here \(B'(D)\times W_0\) is sofic and has the integral determinant bound on its powers, by finite products and [ES05, Theorem 5](../audits/literature/ES05/Yin_U001.md#es05-u001).
Soficity of \(B'(D)\) follows by restriction from \(J\).
Then use the finite index of that direct product in \(V'\times W_0\).

For
\[
                   B'(D_*)\times W_0\ \le\ B'(D)\times W_0          \tag{9}
\]
use the action of the larger group on left cosets of the smaller.
It is amenable in the [sense of C411](Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes).
Each finite test lies in \(B'(D_n)\times W_0\) for some \(n\), and the orbit of the identity coset under this subgroup is finite, by the same coordinate argument used for \(B_n\).
For each point stabilizer the intersection with the smaller group has finite index in the stabilizer.
Indeed the two subgroups are conjugate by some element of \(B'(D_n)\times W_0\) for a sufficiently large \(n\), and both have finite index there.
Thus part 3 of C417 gives equality for (9).
Combining (8) and (9) gives equality for both types of edge groups, with the extra factor throughout.

If \(V'\times W_0\) satisfies complex strong Atiyah and \(W_0\) is torsion-free, so do both edge groups by subgroup restriction.
Hence their regular closures are rank closed by the finite denominator criterion in C417.
Taking the product of our graph with \(W_0\) means taking it at each vertex and edge with the identity on the additional factor.
The resulting group is \(J'\times W_0\), since all stable letters now commute with \(W_0\) and the original relations are unchanged.
By (5) of C417 its additive nullity group is the one for \(V'\times W_0\).
It therefore satisfies complex strong Atiyah.
Starting with \((V')^l\), replace one factor at a time by \(J'\).
The other factors always form a torsion-free sofic group, since \(V',J'\le J\).
This proves the assertion on every finite power of \(J'\).
Finally restrict to the image of \(P\) in \(J\) and intersect with \(J'\).
Soficity, the index bound, torsion-freeness and the integral ranks on powers all restrict as required.

### The specified acting group

In [C555, (3)](Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case) take \(\Lambda=F(B_0)\times {\rm EL}_3(\mathbb Z\langle \mathcal X\rangle)\), with \(B_0,\mathcal X\) finite.
Use \(\Lambda'\) obtained by requiring the elementary matrix to evaluate at zero free symbols to the identity modulo three.
The residual finiteness, torsion-freeness of this kernel and its index bound are proved there.

Every finite product of these kernels and \(L'\)'s is a marked limit, on every finite marking, of subgroups of
\[
                         I+3M_d(\mathbb Z_3)                        \tag{10}
\]
with \(d\) allowed to vary.
For the free factors use the [two unipotent matrices of C377 v5](Yin_C_A0377_v5.md#every-finite-rank-free-group-embeds-in-this-congruence-group) at level three.
For the elementary factor use the additive free module with basis the words of length at most \(n\) in the free symbols, including the empty word.
Send a symbol to three times left concatenation, dropping words longer than \(n\).
This is a representation of the free algebra.
Every nonzero polynomial survives eventually by acting on the empty word, since the nonzero coefficients are multiplied by powers of three without collisions.
On the stated congruence kernel the matrices obtained are identity modulo three.
The natural representation works for \(L'\) and block diagonal products take care of all the factors.
These representations are exact homomorphisms detecting each fixed nonidentity element eventually, as required.

The group (10) is torsion-free, compact three-adic analytic and pro-three by the [calculation in C377 v5](Yin_C_A0377_v5.md#a-torsion-free-congruence-group-at-every-prime).
The same proof in size \(d\) uses the additive layers \(M_d(\mathbb F_3)\) and the minimum valuation of all entries.
Thus its underlying discrete group satisfies complex strong Atiyah by [JZ19, Corollary 1.2(4)](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups).
For convergence one only needs the image groups.
They are residually finite by reducing the three-adic entries modulo powers of three.
Use [C476, part 3](Yin_C_A0476_v1.md#statement) with the sofic determinant bound on them.
Every complex word matrix on a fixed finite marking has rank the limit of integer ranks and hence integral.
Restriction to finite support subgroups completes the verification.

### Scope of the inputs

The property (T) and relative property (T) inputs are accepted at the statements cited above.
For the relative result the original journal page in Sha99 was inspected for the exact plane, generating set and invariant subspace.
The argument uses no Kazhdan constant uniform in the number of color coordinates.
The finite models use local embeddings only for (7).
For (5) the quotient used in the approximation argument is amenable.
No assertion of residual finiteness for (5) or of soficity for arbitrary nonamenable amalgams is needed.
The regular rank inputs are those of C428, C417, C459, C476 and the cited three-adic case of JZ19.
In particular the full group with the congruence factors present need not have integral ranks.
The claim concerns its specified subgroup and its powers.

## Current assessment

[Selected decision](#decision-reviewed-heisenberg-models)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T04:01 |
| status | open |
| reason | The coloring construction, subgroup indices, finite models, graph argument and three-adic application await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Effective presentation and both implications, including the special choice of acting group. |
| argument | [Argument](#argument) | Whole proof including (1)–(10), extra direct factors and passage to the image. |
| dependency | [C556](Yin_C_A0556_v1.md#statement) | Comparison of exponents for inclusions and conjugation, order tests and even mass. |
| dependency | [C553](Yin_C_A0553_v1.md#comparing-the-orders-and-recovering-the-coloring) | Recovery of a finite model from the exponents. |
| dependency | [EJZ10](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Theorem 1.1 at elementary size three over the integers. |
| dependency | [Sha99](../literature/pdf/Sha99.pdf#page=9) | Theorem 2.1, p. 152, on the two-coordinate planes. |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | DW13 v3, pp. 22–25, for HNN normal forms. |
| dependency | [C428](Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) | The extension criterion with a rational representation, applied to all vertex powers. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Parts 2 and 3 for the graph rank comparison, finite index and amenable actions. |
| dependency | [C459](Yin_C_A0459_v1.md#statement) | Direct factors including the additional sofic factor. |
| dependency | [C555](Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case) | Choice of the acting group, residual finiteness, congruence kernel and index. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#a-torsion-free-congruence-group-at-every-prime) | Torsion-free compact analytic congruence groups and explicit embeddings of finite-rank free groups at level three. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Corollary 1.2(4) for the underlying discrete groups. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Convergence of complex ranks on image groups. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Integral determinant bound on sofic groups. |
| support | [C554](Yin_C_A0554_v1.md#a-sofic-group-with-a-commuting-letter) | Finite tables and the section construction. |
| support | [C411](Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes) | The convention for amenable actions on sets. |

### Decision reviewed-heisenberg-models

| Field | Value |
| --- | --- |
| date | 2026-12-14T04:41 |
| status | proved |
| reason | The smaller subgroups transport every required central order. The kernel of the triangular action admits finite tables with free letters. The congruence vertex and the two types of loop preserve the required integer ranks after adding direct factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Effective presentation and both implications, including the special choice of acting group. |
| argument | [Argument](#argument) | Whole proof including (1)–(10), extra direct factors and passage to the image. |
| dependency | [C556](Yin_C_A0556_v1.md#statement) | Comparison of exponents for inclusions and conjugation, order tests and even mass. |
| dependency | [C553](Yin_C_A0553_v1.md#comparing-the-orders-and-recovering-the-coloring) | Recovery of a finite model from the exponents. |
| dependency | [EJZ10](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Theorem 1.1 at elementary size three over the integers. |
| dependency | [Sha99](../literature/pdf/Sha99.pdf#page=9) | Theorem 2.1, p. 152, on the two-coordinate planes. |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | DW13 v3, pp. 22–25, for HNN normal forms. |
| dependency | [C428](Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) | The extension criterion with a rational representation, applied to all vertex powers. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Parts 2 and 3 for the graph rank comparison, finite index and amenable actions. |
| dependency | [C459](Yin_C_A0459_v1.md#statement) | Direct factors including the additional sofic factor. |
| dependency | [C555](Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case) | Choice of the acting group, residual finiteness, congruence kernel and index. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#a-torsion-free-congruence-group-at-every-prime) | Torsion-free compact analytic congruence groups and explicit embeddings of finite-rank free groups at level three. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Corollary 1.2(4) for the underlying discrete groups. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Convergence of complex ranks on image groups. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Integral determinant bound on sofic groups. |
| support | [C554](Yin_C_A0554_v1.md#a-sofic-group-with-a-commuting-letter) | Finite tables and the section construction. |
| support | [C411](Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes) | The convention for amenable actions on sets. |
| review | [Independent finding R501](../audits/reviews/Yin_R_A0501_v1.md#finding) | The construction and both implications, source interfaces, the finite-index kernel, graph, all powers and the three-adic application. |
| support | [Dey65](../literature/pdf/Dey65.pdf#page=17) | Theorem (7.1), p. 77, for the residual finiteness of a free product, attributed there to Gruenberg. The proof here uses explicit permutations. |
| support | [Section convention](Yin_C_A0377_v4.md#a-wreath-embedding-with-a-fixed-action-convention) | The argument in (6) and (7) of C557 uses free letters on a coset space and the subsequent finite approximation uses the section cocycle. |
