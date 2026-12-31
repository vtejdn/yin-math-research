---
author: Yin
---

# Retaining prescribed edge groups in unrestricted wreath products

For A0006 v2 on S42, the finite approximations must retain the edge relations as well as the separate vertex groups.
This matters when replacing finite windows by copies in an unrestricted power.
We keep the prescribed subgroups in fixed slots of each window and separate reduced paths by keeping track of finite permutations.

## Statement

### A family with specified injections

Use countable groups, except that an ambient unrestricted power may be uncountable.
Fix countable groups \(A_\lambda\) as edge groups.
Each member \(L\) of a family \(\mathscr L\) has specified injections \(A_\lambda\to L\), possibly several per \(\lambda\), or none.
Members with the same underlying group and different choices of injections are allowed.

For a finite connected graph, allowing loops and multiple edges, use at each vertex any finite nonempty direct product of members of \(\mathscr L\).
Use one \(A_\lambda\) at each edge, and at each end independently use a specified injection into **one** factor of the corresponding vertex product.
Thus the incidence maps include no choice of an extra twist unless it is among the specified injections.
The same injection may be used any number of times.

Assume that the fundamental groups of all these graphs belong to a class \(\mathcal C\) of countable groups satisfying [C2586 (1)](Yin_C_A2586_v1.md#statement) for every finite nonempty list with repetitions.
This means MDC for the product of the separate Bernoulli orbit relations on independent uniform labels.

### Enlarging the vertices

Allow the following replacements of \(L\in\mathscr L\), all at once.
Take any countable amenable group \(P\) and a countable subgroup of
\[
                    L^P\rtimes P,\qquad
                   (p\cdot f)(s)=f(p^{-1}s),                         \tag{1}
\]
where the power allows **all** functions \(P\to L\).
Use any collection of the original specified injections placed at single positions of the power, with identity elsewhere, provided their images belong to the subgroup.
Use no additional conjugations or changes of parameter in this prescription.
The group and the specified positions can differ for every replacement.

The hypothesis on all the graphs still holds for the enlarged family, after enlarging \(\mathcal C\) while preserving its product condition.
One may keep earlier members and iterate the operation.
One may also use countable connected graphs.
For every resulting fundamental group \(G\),
\[
                         \mathcal P_G(T)\ge0                           \tag{2}
\]
for every finite matrix \(T\) over \(\mathbb ZG\), with left convolution, regular trace summed on matrix diagonals and zero omitted.
Thus both questions of A0006 have a common lower bound zero here.
The assertion needs no residual finiteness of the \(A_\lambda\).

## Argument

### Finite permutation extensions

First consider a finite graph whose vertex groups are \(D_v\rtimes S_v\).
Here \(D_v\) is a finite direct product as in the original hypothesis and \(S_v\) is finite, permuting identical factors and their corresponding injections.
Assume each incidence is a prescribed injection into one factor of \(D_v\).
Use the path groupoid and reduced path test of [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) with the rightmost term acting first as in [C695](Yin_C_A0695_v1.md#argument).
An edge from \(v\) to \(w\) satisfies \(e i_e(a)=j_e(a)e\), for the initial and final maps \(i_e,j_e\).

Let \(S=\prod_v S_v\).
Form a graph on the same vertices with groups \(D_v\), replacing each unoriented edge by one copy per \(r\in S\).
For its orientation \(e:v\to w\), give the copy indexed by \(r\) the two injections
\[
                   r_v^{-1}\cdot i_e,\qquad r_w^{-1}\cdot j_e,
\]
where the action is on the values of the injection.
For a loop this uses the same component of \(r\) on both sides.
They are allowed injections, so the fundamental group \(M\) of this graph belongs to \(\mathcal C\).

Starting at any \(r\in S\), read paths in order of application.
An element \((d,s)\) at \(v\) moves \(r\) to \(r'=s r\), using the inclusion \(S_v\le S\), and outputs the vertex label \((r'_v)^{-1}\cdot d\) in \(D_v\).
An edge leaves \(r\) fixed and outputs its copy indexed by \(r\), using reverse orientation for the reverse crossing.
This respects vertex multiplication.
Indeed for a product \((d,s)(b,t)\) with intermediate state \(r'=t r\) and final state \(r''=s r'\) the output at \(v\) is
\[
        ((r''_v)^{-1}\cdot d)((r'_v)^{-1}\cdot b)
                       =(r''_v)^{-1}\cdot\big(d(s\cdot b)\big).
\]
The edge relations hold by the two injections, since the incident elements do not change the state.
Opposite edges with no intervening label output mutually inverse crossings.

For a based loop \(g\) the state change is left multiplication by an element \(\sigma_g\in S\).
Define \(k_g(r)\in M\) by the output loop **ending** at state \(r\), that is, starting at \(\sigma_g^{-1}r\).
The rules above descend to the loop group and give
\[
             k_{g h}(r)=k_g(r) k_h(\sigma_g^{-1}r).
\]
This gives a homomorphism to \(M\wr S\) with the regular shift in (1).

It is injective.
For a reduced loop with positive crossing count, consecutive opposite crossings give different copies when the intervening \(s\) is nontrivial, because it changes the state by left translation.
When \(s=1\), the label \(d\) lies outside the intervening incidence group and its translate remains outside the translated incidence group.
Thus the output loop is still reduced with positive crossing count.
For a nonidentity vertex label alone, either \(\sigma_g\ne1\) or every output vertex label is nonidentity.
The embedding follows.
By [C2694](Yin_C_A2694_v1.md#closure-under-graph-actions), one can add all finite \(S\), these wreath products and their subgroups retaining the product condition.
Use that enlarged class below.

### A window for one factor

Use a finite word test in a finite graph with vertex products of the new members.
Choose a base vertex and based paths representing the generators used in the test, with inverse paths for inverse letters.
Fix reductions of the finitely many test loops to reduced loops.

At one factor of a vertex use (1), with multiplication \((f,p)(g,q)=(f(p\cdot g),p q)\).
Choose \(0<\delta<1\).
Use a finite list \(B\subset P\) of positions including the identity, the positions of all the incidences at this factor and any other required coordinates described below.
Include all the shifts used in the paths and reductions, their inverses and the intermediate products in a finite list of shifts.
Take a finite nonempty right Følner set \(W\subset P\) for which the following properties hold with uniform \(x\in W\).

* \(x B\subset W\) with probability greater than \(1-\delta\).
* \(x p^{-1}\in W\) with probability greater than \(1-\delta\) for each listed shift \(p\).

Indeed the first property uses a finite union bound, and for finite \(P\) one may use the whole group.
Choose distinct slots \(u_s\in W\) for \(s\in B\), possible since the first property holds somewhere.
Choose a permutation \(\tau_x\) of \(W\) carrying \(u_s\) to \(x s\) for all \(s\in B\) whenever the first property holds.
Call these \(x\) good.
Elsewhere choose any permutation.
Set
\[
                        f_x(u)=f(x^{-1}\tau_x(u))\qquad(u\in W).
\]
In particular at good \(x\), a function supported at \(s\in B\) is read exactly at slot \(u_s\), with no other support.

Extend the partial bijection \(x\mapsto x p^{-1}\) within \(W\) to a permutation for each used \(p\), using the identity for \(p=1\).
For a letter \((f,p)\), write \(x'\) for the new state and use the label
\[
                   (f_{x'},\tau_{x'}^{-1}\tau_x)
                     \in L^W\rtimes\operatorname{Sym}(W).               \tag{3}
\]
If we read \((f,p)(g,q)\) from \(x\) with \(x'=x q^{-1},\ x''=x' p^{-1}\) both in \(W\), then the two-step state and label are exactly those for the product.
The permutations telescope and the shifted value of \(g_{x'}\) at \(u\) is
\[
         g\big((x')^{-1}\tau_{x''}(u)\big)
                   =g\big(p^{-1}(x'')^{-1}\tau_{x''}(u)\big).
\]
This gives precisely \((f(p\cdot g))_{x''}\).
In particular inverse letters can act by actual inverses, with agreement with the formula for the inverse element except on a set of small measure.
The identity has the identity formula everywhere.

A nonidentity shift \(p\) on a successful step with good endpoints gives a nonidentity permutation in (3).
Indeed \(\tau_x(u_1)=x\) and \(\tau_{x'}(u_1)=x'\ne x\).
For an element with trivial shift, any tested nonidentity value at an included position survives in (3) at good \(x\).
These facts are why the window has prescribed slots.

### Applying the windows to the paths

Replace each factor by the group in (3), taking separate windows and state variables in all the factors and vertices.
At each incidence use the prescribed injection into \(L\) at its slot in the corresponding finite power.
The resulting graph has fundamental group \(M'\) in the enlarged class by the finite permutation step, taking \(S_v\) to be the product of the finite permutation groups at \(v\).
Use its Bernoulli shift times the finite uniform set of state tuples.
Vertex elements act by the changes of states and the shifts by their labels (3) in the vertex group of \(M'\).
Use the same maximal tree on the two underlying graphs.
Edges leave all states fixed and act by their corresponding edge symbols in \(M'\), with opposite orientations inverse and tree symbols the identity.
Thus path products are evaluated in the maximal tree presentation, retaining their interpretation as paths when testing reduction.

All these maps are probability preserving bijections in the full group of the product of the Bernoulli orbit relation and the finite full relation.
Indeed the state changes are permutations, and at each initial state the map on the other coordinate is a shift by a specified element of \(M'\).
At an incidence the vertex formula for any required edge element uses exactly its prescribed slot whenever the corresponding state is good.
Thus the edge relations hold with error tending to zero.
The vertex multiplication formula has the same property by the window calculation.
The error is measured by probability of disagreement.
It is invariant under left or right composition with a common probability preserving bijection, so for each chosen reduction the total error tends to zero by the finite number of steps.
Use actual inverses for inverse occurrences of the chosen generators.
The same error bound applies since evaluating the reverse path differs from the inverse map by at most the sum of its finitely many inverse errors.

Here are the additional finite choices of positions required in \(B\).
For a reduced loop with positive crossing count, consider each pair of consecutive opposite edges and the intervening vertex element, which is outside the incidence image there.
If any shift in this element is nonidentity, on successful steps with good endpoints (3) has nontrivial permutation part, which suffices.
With all shifts trivial, there is a nonidentity entry in a factor or position other than the specified one, or the value at the specified slot lies outside the indicated image in \(L\).
In the former case include one such witness position in that factor's \(B\).
In the latter the position is already included.
In either case (3) stays outside the incidence image at good states.
For a nonidentity vertex label with no crossings use a nontrivial shift or retain one nonidentity value in the same way.

These are finitely many choices made before the Følner sets.
Every current state tuple has uniform distribution since all updates are permutations.
Thus all tested reductions and all the requirements on the reduced paths succeed together with probability tending to one.
The labels of a reduced loop with positive crossing count still give a reduced loop in the graph for \(M'\), even if some of the crossings use tree edges.
A reduced nonidentity vertex label also remains nonidentity.
Conditioned on the initial state tuple, the product of labels is fixed independently of the Bernoulli point.
Every nonidentity label product in \(M'\) moves almost every such point.
For a reduced identity the state and label formula is the identity.
This proves the finite word approximation.

### Applying the determinant hypothesis

For a finite list use the models independently in the new entries and actual Bernoulli shifts for unchanged groups.
The product of the model relations has MDC.
Indeed the Bernoulli factors are in the enlarged class after the finite permutation step.
The finite full relations give just a matrix amplification with division of the inner trace by the size of the finite set, as in [C2695](Yin_C_A2695_v1.md#applying-the-determinant-condition).
This preserves the sign with zero omitted.
The finite word criterion [C2694 (2)](Yin_C_A2694_v1.md#a-test-on-probability-spaces) now gives the product hypothesis on all the new groups, retaining unchanged entries.
The single-group sign (2) follows by using constant coefficients.

Taking trivial \(P\) leaves a chosen member with all its injections available.
This permits iteration.
For countable graphs each finite list of tested loops lies in a finite connected subgraph of groups.
Its loop group embeds by the same reduced path criterion.
One can thus use those finite graphs for the word tests, or take the countable increasing union by C2694.

The finite state construction has a related precedent in [BS22b](../audits/literature/BS22b/readme.md#unaudited-discovery-overview) for metric approximations of unrestricted wreath products with amenable acting group.
The proof here supplies the prescribed slots and the reduced path tests and uses no metric approximation hypothesis on the lamp groups.

## Current assessment

[Selected decision](#decision-reviewed-wreath-incidences)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:52 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Preservation under amenable shifts on unrestricted powers for graphs with specified injections into coordinate groups. |
| argument | [Argument](#argument) | Finite permutation extensions by parallel edges, window permutations, preservation of incidences and reduced paths, full group models and iteration. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Path and maximal tree presentations and the reduced path criterion. |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Orientation convention for the path groupoid. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Definition of the product condition. |
| dependency | [C2694](Yin_C_A2694_v1.md#decision-reviewed-graph-wreath) | Finite word criterion, finite shifts, subgroups, increasing unions and the passage to the integral sign. |
| dependency | [C2695](Yin_C_A2695_v1.md#decision-reviewed-amalgam-actions) | Finite full relations as normalized matrix amplifications. |
| support | [BS22b](../audits/literature/BS22b/readme.md#unaudited-discovery-overview) | Related finite approximations for an unrestricted wreath product. |

### Decision reviewed-wreath-incidences

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:57 |
| status | proved |
| reason | The final state in the finite embedding gives the correct shift multiplication. Fixed slots in the variable windows preserve all used incidences and a witness for each excluded cancellation, which suffices for the joint word tests. The incidental reference in a dependency reported by the reviewer supplied no earlier finding on this argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Preservation under amenable shifts on unrestricted powers for graphs with specified injections into coordinate groups. |
| argument | [Argument](#argument) | Finite permutation extensions by parallel edges, window permutations, preservation of incidences and reduced paths, full group models and iteration. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Path and maximal tree presentations and the reduced path criterion. |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Orientation convention for the path groupoid. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Definition of the product condition. |
| dependency | [C2694](Yin_C_A2694_v1.md#decision-reviewed-graph-wreath) | Finite word criterion, finite shifts, subgroups, increasing unions and the passage to the integral sign. |
| dependency | [C2695](Yin_C_A2695_v1.md#decision-reviewed-amalgam-actions) | Finite full relations as normalized matrix amplifications. |
| support | [BS22b](../audits/literature/BS22b/readme.md#unaudited-discovery-overview) | Related finite approximations for an unrestricted wreath product. |
| review | [R2684](../audits/reviews/Yin_R_A2684_v1.md#finding) | Independent review of the statement and argument, including both constructions, the finite estimates, repeated entries and iteration. The finding records the surrounding dependency text displayed in the passage search. |
