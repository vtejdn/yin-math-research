---
author: Yin
---

# Twisted graph products and quotients of the position group

For A0006 v2 on S42, [C2694](Yin_C_A2694_v1.md#closure-under-graph-actions) uses the action on the sites of a graph product.
In a graph of groups, following a loop of site identifications can also act on a site group by an automorphism.
The following test keeps those automorphisms.
It allows different quotients of the position group for different orbits of sites.

## Statement

### Graph and transport data

Use countable groups and countable simple graphs.
Use the product condition of [C2586 (1)](Yin_C_A2586_v1.md#statement) for a finite nonempty list of groups.
It requires the measure-theoretic determinant condition MDC on the product of their separate Bernoulli orbit relations on \(B_H=[0,1]^H\), with independent uniform labels and shifts \((p x)_q=x_{p^{-1}q}\).
Use [C2535](Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) for the integral kernels and the trace.
Suppose \(\mathcal C\) is a class satisfying that product condition on every such list with repetitions.

Let \(P\in\mathcal C\) act by graph automorphisms on the set of sites \(E\).
At each \(v\) take a group \(A_v\).
Use isomorphisms \(\alpha(p,v):A_v\to A_{pv}\) with
\[
           \alpha(pq,v)=\alpha(p,qv)\alpha(q,v).
\]
They define the action on the graph product \(K\) of the \(A_v\), the free product with commutations imposed at adjacent sites.
Take \(G=K\rtimes P\).
Write \(v_i\) for orbit representatives, \(H_i\) for their stabilizers and \(A_i^0=A_{v_i}\).

### The finite test

For any finite set \(F\) of sites use just the orbits meeting \(F\).
Prescribe any finite set \(L_i\subset A_i^0\) in each of these orbits.
Require simultaneous choices of the following data.

1. Choose normal subgroups \(N_i\) of \(P\) such that
   \[
        Q_i=P/N_i,\qquad Q_{ij}=P/(N_iN_j)
   \]
   belong to \(\mathcal C\), with \(\bar H_i\), the image of \(H_i\) in \(Q_i\), amenable.
   Bars on elements will refer to \(Q_i\) when the orbit is \(i\).
   The map \(a v_i\mapsto\bar a\bar H_i\) must separate distinct sites in \(F\) of type \(i\).
2. In \(Q_{ij}\), use the double coset of the image of \(a^{-1}b\) for the ordered pair \(a v_i,b v_j\), with the images of \(H_i,H_j\) acting on the left and right.
   Among pairs of **distinct** sites in \(F\) of types \(i,j\), no edge and nonedge may have the same double coset.
   This includes \(i=j\), and the double coset does not depend on the representatives \(a,b\).
3. Choose a group \(D_i\in\mathcal C\), an action \(\beta_i:\bar H_i\to\operatorname{Aut}(D_i)\) and a homomorphism \(f_i:A_i^0\to D_i\) injective on \(L_i\), with
   \[
              f_i\alpha(h,v_i)=\beta_i(\bar h) f_i
                              \qquad(h\in H_i).                        \tag{1}
   \]

If this test holds, one may adjoin all the resulting \(G\) to \(\mathcal C\) while retaining the same product condition on all finite lists.
In particular for each such \(G\) and every finite matrix \(T\) over \(\mathbb ZG\),
\[
                  \mathcal P_G(T)\ge0                                  \tag{2}
\]
with left regular convolution, trace summed on matrix diagonals and zero omitted.
This gives a common bound for both questions of A0006 on these groups.

### Special cases

* It suffices that the site groups be in \(\mathcal C\) and the stabilizers be amenable, with **arbitrary** transports.
  More generally, for each orbit allow a fixed normal subgroup \(N_i\) of \(P\) in \(H_i\) acting trivially on \(A_i^0\), with the quotient membership and amenability in part 1.
* For just a single \(G\) with amenable stabilizers and sofic site groups, the single Bernoulli condition \(\mathsf B(P)\) suffices for \(\mathsf B(G)\) and (2), even with arbitrary transports.
  This last statement does not assume the product condition for repetitions of \(P\).

## Argument

### Choosing the group element at a color

Use the full group criterion of [C2694 (2)](Yin_C_A2694_v1.md#a-test-on-probability-spaces).
For each new entry of the list take words in position letters and vertex group letters with inverses, allowing all such elements as generators.
Write the result in \(G\) as \((k,p)\).
For a letter \(b\in A_v\) with position product \(a\) to its left, its contribution to \(k\) is \(\alpha(a,v)b\) at \(a v\), in the order written.
Use \(F\) containing all the original and moved sites.
For each nontrivial \(k\), reduce this product by commuting syllables of adjacent groups and merging syllables as in [C1812](Yin_C_A1812_v1.md#argument).
Its nonempty reduced sequence has a distinct nonneighbor between consecutive uses of a site.
For each of those reduced syllables transport its value back to its orbit representative by a fixed choice of representative for the site.
Include all those values and the identities in the \(L_i\), then choose the data of the test.

Use the product \(X\) of \(B_P\), the \(B_{Q_i}\) and the \(B_{Q_{ij}}\) for unordered pairs of types, allowing a separate factor for \(i=j\).
Let \(P\) act diagonally on these factors by the given quotient maps and by the original Bernoulli shift on the first factor.
Its action belongs to the full group of the product of the separate orbit relations.
Use independent label fields within these Bernoulli factors by splitting the digits of the uniform labels.

For \(v=c v_i\in F\) fix \(c=c_v\).
At \(x\in X\) choose a lift \(l_x(v)=\bar c\bar h\) in \(Q_i\) of its coset by minimizing an independent continuous label field on \(\bar c U_i\), for a finite nonempty left Følner set \(U_i\) in \(\bar H_i\).
Use one field per orbit and resolve the null event of ties measurably.
For every tested pair \(v,a v\) this gives
\[
                     l_{a x}(a v)=\bar a\, l_x(v)                       \tag{3}
\]
with probability arbitrarily near one, simultaneously for the finitely many requirements.
Indeed the two sets of positions at \(a x\) are \(\overline{c_{av}} U_i\) and \(\bar a\bar c_v U_i\).
Their prefixes differ on the right by a fixed element of \(\bar H_i\).
The probability of different minima is the size of their symmetric difference divided by the size of their union, made small by the Følner choices.

Use the homomorphism
\[
                  d_x(v)=\beta_i(\bar h)^{-1} f_i\alpha(c,v_i)^{-1}
                            : A_v\longrightarrow D_i .                 \tag{4}
\]
For a given lift this does not depend on the representative \(c\).
Changing it to \(c t\), \(t\in H_i\), changes \(\bar h\) to \(\bar t^{-1}\bar h\), and the changes cancel by (1).
In (3) we can therefore use \(a c\) as representative of \(a v\) on the left, giving
\[
                       d_{a x}(a v)\alpha(a,v)=d_x(v).                 \tag{5}
\]
Also every selected syllable of a reduced word has nonidentity image under (4), for every choice of lift.

### Keeping precisely the induced graph

After the Følner choices, each site of \(F\) has only finitely many possible lifts.
For an ordered pair of types \(i,j\), let \(Z_{ij}\subset Q_{ij}\) consist of all \(u^{-1}w\) obtained from possible lifts of ordered edges of these types in \(F\), projected to \(Q_{ij}\).
Use both orders of each edge.
The resulting sets are finite.
By part 2 no such difference can occur for any possible lifts of a distinct pair of those types in \(F\) which is a nonedge.
Indeed the difference lies in the prescribed double coset because right multiplication on either lift by a stabilizer changes it only within that coset.

At the lift \(l=l_x(v)\) use the following color.

* Record \(i\) and a finite random name at \(l\) in \(Q_i\).
* For each \(j\), project \(l\) to \(u\in Q_{ij}\).
  Record a finite name at \(u\) and a list of the names at \(u z\) for \(z\in Z_{ij}\), using the same name field for both orders of the pair of types.

Use independent uniform finite names on the group positions in each field, independently of the lifting fields.
Both sites and names are evaluated at \(x\).
On any prescribed finite list of distinct positions of a field the names are all distinct with probability arbitrarily near one for a sufficiently large alphabet.
Apply this to all the finitely many positions that could be read by these rules.
In each orbit the distinct cosets in part 1 now give distinct colors at the tested sites, except on the small exceptional event.

On the finite set of possible color records join two **distinct** colors of types \(i,j\) if the name at the second projected lift in \(Q_{ij}\) occurs on the first list for \(j\), or the reverse test succeeds.
On the event just specified, a match in the first test is equivalent to \(w=u z\) for a listed \(z\), with \(w\) the second projected lift.
Thus on \(F\) exactly the edges are preserved, in both directions.
By the shift convention, whenever (3) holds the whole color at \(a v\) evaluated at \(a x\) equals that at \(v\) evaluated at \(x\).
Projection commutes with the common left translation, and the extra names use right multiplication.

### The word test and the product trace

Take the graph product \(K'\) putting \(D_i\) at each color of type \(i\).
On \(B_{K'}\times X\) use the position action on \(X\) alone.
At a site \(v\) apply on \(B_{K'}\) the shift by the image (4) of the letter at its current color, leaving \(x\) fixed.
These transformations preserve probability, belong to the full group of the product of the separate orbit relations and use actual inverses.
The possible lifts and colors for each used site are finite and measurable.
One can omit all lamp factors for tests without site letters.

With products acting from the rightmost letter first, a site letter with left position product \(a\) is read at \(a^{-1}p x\).
By (3) and (5) its color and image there are those of its transported element at \(a v\) read at \(p x\), off a set of arbitrarily small measure.
The finitely many translated exceptions have arbitrarily small union by invariance.
Require also the induced graph test at \(p x\).
On this event the word acting on \(B_{K'}\) is the homomorphic image of \(k\) from the induced product on the moved sites, by the colors and (4) at \(p x\).
The induced product embeds in \(K\) by retraction deleting the other sites.
Identity words remain identities.
For \(k\ne1\) every syllable of its chosen reduced product survives, and the intervening nonneighbors are preserved.
The reduced word criterion of C1812 therefore gives a nonidentity image.

If \(p\ne1\) the \(B_P\) shift moves almost every point without any success requirement.
For \(p=1\), conditional on \(x\) in the good event, the essentially free Bernoulli shift of \(K'\) gives the correct identity indicator as fixed point probability.
This proves the finite word approximation.

For a finite list take the above models independently in the new entries and the actual shifts in unchanged entries.
The product of all model relations has MDC by C2586, part 1, applied to all the \(D_i\) with the needed multiplicities in the finite color graphs and the individual position and quotient groups.
Thus C2694 gives the full product condition, including repetitions, and constant coefficients give (2).

### Checking the special cases

When \(N_i\le H_i\) the site map into \(Q_i/\bar H_i\) is injective.
For \(N_i\le H_i,\ N_j\le H_j\), the inverse image of the projected double coset of \(r\in P\) is
\[
                H_i r H_j N_iN_j=H_i r H_j,
\]
by normality and the two inclusions.
Adjacency is constant on ordered pairs with the same original double coset, by the action of \(P\).
The action on \(A_i^0\) factors through \(\bar H_i\) by the triviality hypothesis, so use \(f_i\) the identity.
Take all \(N_i\) trivial for amenable stabilizers.

In this last case all the label fields for the positions can be put on **one** \(B_P\) by splitting its independent uniform variables as in C2535.
All use the same shift of \(P\).
For a single output with sofic site groups, C2586, part 2, permits adding those individual groups to the one Bernoulli test for \(P\).
Part 1 forms the finite color graph product while retaining the \(P\) coordinate.
Thus the model uses a relation with MDC even in this case, proving the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-orbit-transports)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:31 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Twisted graph actions, simultaneous quotient tests, the joint determinant conclusion and the single Bernoulli case. |
| argument | [Argument](#argument) | Equivariant lifts and transported elements, ordered pair tests, word approximation and the product trace. |
| dependency | [C1812](Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) | Criterion for nontrivial reduced words on an induced graph. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured determinant conventions and independent fields on one Bernoulli shift. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Joint hypothesis, formation of finite graph products in blocks and addition of sofic groups. |
| dependency | [C2694](Yin_C_A2694_v1.md#decision-reviewed-graph-wreath) | Finite word criterion for the product of orbit relations and the position convention. |

### Decision reviewed-orbit-transports

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:35 |
| status | proved |
| reason | The image of every retained syllable is given by the same transport at the final position. The projected names distinguish the prescribed edge and nonedge pairs, and the original shift detects any residual position element. The product test and the single Bernoulli special case therefore apply with the stated hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Twisted graph actions, simultaneous quotient tests, the joint determinant conclusion and the single Bernoulli case. |
| argument | [Argument](#argument) | Equivariant lifts and transported elements, ordered pair tests, word approximation and the product trace. |
| dependency | [C1812](Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) | Criterion for nontrivial reduced words on an induced graph. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured determinant conventions and independent fields on one Bernoulli shift. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Joint hypothesis, formation of finite graph products in blocks and addition of sofic groups. |
| dependency | [C2694](Yin_C_A2694_v1.md#decision-reviewed-graph-wreath) | Finite word criterion for the product of orbit relations and the position convention. |
| review | [R2680](../audits/reviews/Yin_R_A2680_v1.md#finding) | Independent review of the full statement and argument, including the quotient tests, transport identity, finite names, trace and both special cases. |
