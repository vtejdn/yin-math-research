---
author: Yin
---

# Character differences of unbounded coset coefficients and cancellation on intersections

A finite sum of translated affiliated coefficients can be square integrable without any summand being square integrable.
When one of the subgroups is abelian, translations of its dual group recover a whole family of square integrable differences of its coefficient.
The Fourier coefficients of each difference are determined by the **total**.

I obtained the result for Yin on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions), including the use of these differences on sums of translated abelian fractions.
For exact zero relations we also give a decomposition theorem whenever each coefficient can be made square integrable by a nonzero Laurent polynomial.
This extends [the linear relation argument of C2041](Yin_C_A2041_v1.md#statement).
It places a condition on the coefficients and allows arbitrary intersections among the finitely generated free abelian subgroups.
The [two-direction result of C1934](Yin_C_A1934_v1.md#statement) and [the ordering in C1936](Yin_C_A1936_v1.md#statement) treat unrestricted affiliated coefficients under their group hypotheses.

## Statement

Let \(G\) be a discrete group with its left regular representation, group trace and affiliated algebra \(U_G=L^0(\mathcal N(G))\).
Use the trace Hilbert space \(L^2(\mathcal N(G))=\ell^2(G)\).
Given finitely many left cosets \(C_i=g_i H_i\), suppose
\[
             u=\sum_i g_i f_i\in L^2(\mathcal N(G)),
                                 \qquad f_i\in U_{H_i}.
\]
Fix a position \(i\) with \(H=H_i\) finitely generated free abelian.
The other subgroups may be arbitrary.
For \(j\ne i\) such that \(C_i\cap C_j\ne\varnothing\) choose \(h_j\in H\) with
\[
             C_i\cap C_j=g_i h_j E_j,\qquad E_j=H\cap H_j,
\]
and let \(J\) index these positions.
For independent choices of unitary characters \(\chi_j\) on \(H\) trivial on \(E_j\), write \(R_{\chi_j}\) for the action on \(U_H\) given on monomials by \(h\mapsto\chi_j(h)h\), a translation on the dual group.

Then the following identity holds in \(U_H\), and the right side is a Fourier series converging in \(L^2\):
\[
 \boxed{\quad
   \prod_{j\in J}\big(\chi_j(h_j)-R_{\chi_j}\big) f_i
       =\sum_{h\in H}\widehat u(g_i h)
           \prod_{j\in J}\big(\chi_j(h_j)-\chi_j(h)\big)\,h .
       \quad}                                                        \tag{1}
\]
Empty products mean the identity or the scalar one as appropriate.
In particular the norm of the left side in \(L^2\) is at most \(2^{|J|}\|u\|_2\), uniformly in the characters.
No rationality or approximation hypothesis on \(G\) is used.

### Exact cancellation

For every finitely generated free abelian \(H\), let \(\mathcal B(H)\) be a complex vector subspace of \(\ell^2(H)\) containing the finitely supported sequences.
Require stability under group isomorphisms, translations, multiplication of coefficients by unitary characters, and restriction to and extension by zero from subgroups.
These requirements are on the family of spaces with the indicated source and target groups.
The full square integrable spaces and the finitely supported spaces are examples.
Identify the sequences with their \(L^2\) functions on the dual tori.
Put
\[
 \begin{split}
      K_H&=\operatorname{Frac}\mathbb CH,\\
      \mathcal M(H)&=\{f\in U_H:
           p f\in\mathcal B(H)\text{ for some }0\ne p\in\mathbb CH\}
                          =K_H\mathcal B(H).                          \tag{2}
 \end{split}
\]
The product of spaces denotes finite sums of products.
The equality follows by clearing a common Laurent denominator and using translation stability.
Such denominators are affiliated units by the one-variable root bound and Fubini.

Suppose all \(H_i\) are finitely generated free abelian, \(f_i\in\mathcal M(H_i)\) and \(u=0\).
Then the relation is a sum of transfers on the actual pairwise intersections.
Precisely, it is generated additively by putting the same translated coefficient with opposite signs in two positions, using on \(C_i\cap C_j=x(H_i\cap H_j)\) any element of \(x\mathcal M(H_i\cap H_j)\).
The intersection is allowed to be a point.
Only nonempty intersections are used.
The inclusions of the coefficient spaces follow by subgroup inclusion and translation, with the original clearing denominator still available.
In particular a single specified summand may be split onto its intersections with all the others.

The proof also gives the following criterion in one group \(H\) for any list \(h_j E_j\) inside it and any \(f\in\mathcal M(H)\).
With the same quantifiers on characters,
\[
   \prod_j\big(\chi_j(h_j)-R_{\chi_j}\big) f=0\quad
                  \text{for all choices}
   \quad\Longleftrightarrow\quad
                         f\in\sum_j h_j\mathcal M(E_j).              \tag{3}
\]
We do not assume that \(\mathcal M(H)\) is a ring.

## Argument

### Isolating one coefficient

Use the [subgroup inclusions of C373 v3](Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings) and the [finite trace measure topology](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).
All identities with unbounded entries use affiliated operations.
In particular a subgroup element in the affiliated sense which is square integrable in the ambient trace is square integrable in its own trace, by spectral cutoffs.
Its Fourier vector is supported in the subgroup, again by approximation with cutoffs.

For each \(j\ne i\) introduce independent infinite cyclic lamps \(v_{j,p}\) at \(p\in G/H_j\), all commuting, in the semidirect product of their direct sum by \(G\) acting on the positions.
Use the [independent differences of C2041](Yin_C_A2041_v1.md#isolating-one-summand), here with the corresponding right unitary multiplied back.
On \(g_i^{-1}u\) apply the commuting maps
\[
                   X\longmapsto v_{j,p_j}X-X v_{j,H_j},
                      \qquad p_j=g_i^{-1}g_j H_j .
\]
The \(j\)-th map kills \(g_i^{-1}g_j f_j\), since the lamp at \(H_j\) commutes with the subgroup algebra and its affiliated operators.
The product therefore gives the same answer on \(f_i\).
This answer belongs to the subgroup with acting group \(H\) and just the \(H\)-orbits of the indicated sites.
It is also square integrable by the computation on \(g_i^{-1}u\).
At the acting index \(h\in H\) its lamp coefficient is
\[
                \widehat u(g_i h)
                          \prod_{j\ne i}(v_{j,p_j}-v_{j,hH_j}).
\]
Indeed each difference preserves the acting label, and the formula follows on finite sums and then in \(L^2\).

For \(j\notin J,\ j\ne i\), the two sites \(p_j,H_j\) are in disjoint \(H\)-orbits.
Negate all lamp unitaries in the first of these orbits while fixing the rest.
This defines a trace-preserving automorphism of the smaller algebra, by the character of the lamp group constant on the indicated orbit of generators with value \(-1\) and trivial elsewhere.
It commutes with the action of \(H\) and fixes \(f_i\).
Averaging with the identity removes the left term of this difference, leaving right multiplication by \(-v_{j,H_j}\), which we undo.
Apply this at every such position.
The resulting equality now uses only \(j\in J\), with the sites indexed by \(H/E_j\).
This already proves (1) if \(J\) is empty.

### Approximate eigenvectors in the lamp space

Write \(\alpha_h\) for conjugation by \(h\in H\).
For a fixed \(j\in J\) and a finite linear combination \(V_j\) of the lamps in its orbit use the map
\[
                         X\longmapsto
                           \alpha_{h_j}(V_j)X-X V_j .
\]
The product of these maps on \(f_i\) is
\[
         \sum_{h\in H}\widehat u(g_i h)
           \prod_{j\in J}
              \big(\alpha_{h_j}(V_j)-\alpha_h(V_j)\big)\,h .         \tag{4}
\]
To see this first translate the site in each family by any element of \(H/E_j\).
This permutation commutes with the \(H\)-action since \(H\) is abelian, so gives an automorphism of the smaller group fixing \(H\).
Apply it to the isolated equality and then use multilinearity.
This translation is performed only **after** isolating the summand.
No permutation extending to the whole \(G\)-set is needed.

In \(H/E_j\) take finite nonempty sets \(A_{j,N}\) with relative symmetric difference tending to zero under each fixed translation.
Use the finite torsion subgroup times increasing boxes in the free coordinates.
With \(\chi_j\) also denoting the quotient character, put
\[
             V_{j,N}=|A_{j,N}|^{-1/2}
                      \sum_{q\in A_{j,N}}\overline{\chi_j(q)}\,v_{j,q},
                 \qquad V_N=\prod_{j\in J} V_{j,N}.
\]
Thus \(\|\alpha_h(V_{j,N})-\chi_j(h)V_{j,N}\|_2\to0\) for each \(h\).
In the product tracial state of the lamps each of these sums has squared norm one and fourth moment at most two, by matching the two unstarred and two starred indices in the expansion.
Different families are independent, so
\[
                         \|V_N\|_2=1,\qquad
                         \|V_N\|_4^4\le 2^{|J|}.
\]
The same bounds hold for any product of a subset of the sums with arbitrary fixed translations, one per family.

Let \(Y_N\) denote (4) with these choices, and let \(a\in L^2(\mathcal N(H))\) be the proposed right side of (1).
Then
\[
                           \|Y_N-V_N a\|_2\longrightarrow0.          \tag{5}
\]
Indeed at each \(h\) the lamp coefficients differ by a term tending to zero in \(L^2\), by telescoping the products and using independence.
Their norms are bounded by \(2^{|J|}|\widehat u(g_i h)|\) each.
Orthogonality of distinct acting labels now gives (5) by dominated convergence.

On the other hand, writing \(b\in U_H\) for the left side of (1), we have
\[
                     Y_N-V_N b\longrightarrow0
                                      \quad\text{in measure}.        \tag{6}
\]
For \(f_i\) replaced in the product of maps and in \(b\) by a group polynomial, this follows by the same coefficient calculation separately on each monomial.
For the general case approximate \(f_i\) in measure by group polynomials, using bounded cutoffs and then \(L^2\) approximation.
The errors tend to zero in measure uniformly in \(N\).
Indeed each term is an approximation error or its character translate multiplied on the two sides by families bounded in \(L^2\).
A product of a family bounded in measure and an error tending to zero in measure tends to zero in measure on either side.
For instance the trace of the part of \(|XY|\) above \(s t\) is at most the sum of the traces of the parts of \(|X|,|Y|\) above \(s,t\), respectively.
Intersect the low subspace of \(|Y|\) with the kernel of the high projection of \(|X|\) times \(Y\).
The codimension lost is bounded by the latter projection trace by polar decomposition, and the product has norm at most \(s t\) on the intersection.
This proves the error assertion by first choosing a fixed upper cutoff for the bounded family.
Finite sums preserve the conclusion, proving (6).

Consequently \(V_N(b-a)\to0\) in measure.
If \(b-a\ne0\), right multiplication by its affiliated inverse between supports gives \(V_N P\to0\) in measure for a fixed nonzero projection \(P\) of \(\mathcal N(H)\).
But
\[
                   \|V_N P\|_2^2=\tau(P),\qquad
                         \|V_N P\|_4^4\le2^{|J|}.
\]
For the first equality the trace of a lamp element times a subgroup element factors, by the identity coefficient and normality.
For the second use \(\|P V_N^* V_N P\|_2\le\|V_N^* V_N\|_2\).
The fourth moment bound and convergence in measure would force the second moments to tend to zero, by Cauchy–Schwarz on the part above any fixed positive threshold.
This contradiction proves (1).

### A filtration by subgroup rank

It remains to prove (3).
Until we return to the original group use additive notation for the indices in a free abelian group \(H\) and write \(z^h\) for the monomial of index \(h\).
Call \(A\le H\) primitive if \(H/A\) is torsion-free, and write \(\operatorname{sat}A=\{h:mh\in A\text{ for some }m\ge1\}\).
With \(K=K_H\) define
\[
   W_{-1}(H)=0,\qquad
   W_d(H)=\sum_{\substack{A\le H\ \mathrm{primitive}\\
                         \operatorname{rank}A\le d}} K\mathcal M(A)
                                                \qquad(d\ge0).
\]
Here rank always means free abelian rank.
One can allow all subgroups of rank at most \(d\) since their saturations have the same rank.

An element \(v\in\mathcal M(H)\) belongs to \(W_d(H)\) exactly when some nonzero Laurent multiple belongs to \(\mathcal B(H)\) and has Fourier support contained in finitely many translates of subgroups of rank at most \(d\).
In one direction clear all the denominators.
In the other direction partition the Fourier coefficients among the cosets by taking them successively and subtracting the pieces already used.
Each step is allowed by restriction and extension in \(\mathcal B\), after translation.
This also gives the test for \(W_{-1}\) with empty support.

For every \(d\ge0\), multiplication gives the isomorphism
\[
 \bigoplus_{\substack{A\le H\ \mathrm{primitive}\\
                        \operatorname{rank} A=d}}
       K\otimes_{K_A}\big(\mathcal M(A)/W_{d-1}(A)\big)
                   \ \simeq\ W_d(H)/W_{d-1}(H).                     \tag{7}
\]
Indeed lower rank terms map into \(W_{d-1}(H)\) and the displayed map is onto.
For injectivity represent a finite sum in its kernel by products of fractions with elements of \(\mathcal M(A)\).
Clear a common nonzero Laurent denominator, including the denominators of the individual representatives on \(A\) and of the lower rank expression for the image.
On the tensor side this is multiplication by a unit of \(K\), and the inputs can now be collected by cosets as \(z^s\otimes b_s\) with \(b_s\in\mathcal B(A)\).
For a fixed \(s+A\) its contribution can cancel only on finitely many translates of subgroups of rank less than \(d\).
Indeed distinct primitive subgroups of rank \(d\) meet in smaller rank, by taking rational spans, and the assertion for the lower rank terms is immediate.
Thus \(b_s\) belongs to \(W_{d-1}(A)\) by the support test.
Every collected term vanishes in (7).
This proves injectivity and shows directly that rotation by a character preserves each summand, with the indicated actions on both factors.

### Removing a difference in a transverse direction

Assume for now that \(E\le H\) is primitive, \(A\) is a primitive subgroup of rank \(d\) and \(A\not\subseteq E\).
For any \(h_0\in H\), **no nonzero vector** in the \(A\)-summand of (7) satisfies
\[
           R_\chi v=\chi(h_0)v\qquad(\chi\in\widehat{H/E}).          \tag{8}
\]
To prove this represent the vector by \(f\in K\mathcal M(A)\).
Choose \(0\ne q\in\mathbb CH\) with \(g=q f\in\mathcal B(H)\) supported in Fourier coordinates on finitely many cosets of \(A\), by the same clearing calculation.
By (8) the expression
\[
                U_\chi=q R_\chi g-\chi(h_0)(R_\chi q)g
\]
belongs to \(W_{d-1}(H)\) for every \(\chi\).
Thus for each \(\chi\) a nonzero Laurent polynomial \(p\) exists for which \(p U_\chi\) has support on some finite union of cosets of rank less than \(d\).

One can take \(p=p(\chi,z)\) to be a **single nonzero Laurent polynomial in both sets of variables**, with one fixed such union, allowing the specialized polynomial to vanish at some characters.
Indeed there are countably many possible finite monomial lists for \(p\) in \(z\) and countably many choices of the covering cosets, since subgroups of \(H\) are finitely generated.
For each choice, vanishing of the Fourier coefficients outside that union imposes linear equations in the listed coefficients.
The matrix has finitely many columns and Laurent polynomial entries in \(\chi\).
This follows from the Fourier formula for \(R_\chi g\) and the finite support of \(q\).
If for every choice some minor using all columns were a nonzero Laurent polynomial, the unitary characters admitting a solution would lie in a countable union of Haar-null sets on the dual torus of \(H/E\).
That is impossible.
For a choice with all such minors identically zero the rows span a proper space over the rational function field in \(\chi\).
Take a nonzero kernel column there and clear its denominators.
The resulting Laurent polynomial identities hold at every character, as claimed.

In the second term of \(p(\chi,z)U_\chi\), choose any character coefficient in the parameter \(\chi\) for which the coefficient of
\[
                     p(\chi,z)\chi(h_0)(R_\chi q)(z)
\]
is a nonzero Laurent polynomial \(a(z)\).
Such a coefficient exists since the joint Laurent ring is a domain.
The chosen coefficient in the whole difference is supported on the fixed lower rank union.
In the first term \(p(\chi,z)q(z)(R_\chi g)(z)\), taking the same coefficient selects finitely many translates of restrictions of \(\widehat g\) to cosets of \(E\).
Indeed each monomial of \(p q\) fixes the required class in \(H/E\) of the index in \(g\).
Since \(\widehat g\) lies on finitely many cosets of \(A\), this restricts it to translates of \(A\cap E\), whose rank is less than \(d\).
All calculations here can be made one Fourier index in \(H\) at a time with finite Laurent sums in the parameter.
It follows that \(a g\in\mathcal B(H)\) has support covered by finitely many lower rank cosets.
Hence \(f\in W_{d-1}(H)\), proving the claim about (8).

### Solving the character equation

First take all \(E_j\) primitive.
Membership in the right side of (3) implies the character equations since a character trivial on \(E_j\) scales \(z^{h_j}\mathcal M(E_j)\) by \(\chi_j(h_j)\).
For the converse take \(f\in W_d(H)\) satisfying the equations, starting with \(d=\operatorname{rank}H\).
In (7) consider the component at one \(A\).
Every factor for which \(A\not\subseteq E_j\) can be removed from the product on that component.
Indeed for any fixed choices of all the other characters, the remaining vector after applying their factors satisfies (8) and hence is zero.
Repeat this for each removable factor.
If no factors remain the component is zero.

For every factor left, \(A\subseteq E_j\), so the rotation acts trivially on the second tensor factor in (7).
Write the component using a finite independent list over \(K_A\) in that factor.
Each coefficient in \(K\) then satisfies the product equation for just the remaining indices, by independence after scalar extension.
The [rational character calculation of C2041 (6)–(7)](Yin_C_A2041_v1.md#passing-to-actual-intersections) puts this coefficient in the sum of \(z^{h_j}K_{E_j}\) over those indices.
Indeed our factor differs from its \(1-\chi_j(h_j)R_{\chi_j^{-1}}\) by multiplication by \(-R_{\chi_j}\).
In the ordered series expansion the character tests restrict the support to the indicated cosets and the compatible retractions in C2041 recover rational coefficients there.

Choose representatives of the second factors in \(\mathcal M(A)\).
Multiplying the recovered fractions by the representatives gives elements of \(z^{h_j}\mathcal M(E_j)\), since \(A\subseteq E_j\) and (2) is stable under extension inside the larger group and multiplication by \(K_{E_j}\).
These elements still belong to \(W_d(H)\) by construction.
Subtract them for all the finitely many occupied components.
The remainder belongs to \(W_{d-1}(H)\) and still satisfies the original product equation since each subtracted summand does.
Descending to \(W_{-1}(H)\) proves (3) in the primitive case.

For general \(E_j\) take \(H'=NH\) with \(N\ge1\) divisible by all orders \([\operatorname{sat}E_j:E_j]\).
Then \(H'\cap E_j=H'\cap\operatorname{sat}E_j\) is primitive in \(H'\).
Split \(f\) into the parts of the finite quotient \(H/H'\) by averaging character rotations with the corresponding inverse phases.
The parts still satisfy the product equations by commutativity.
Each part has form \(z^a f_a\) with \(f_a\in\mathcal M(H')\).
To verify this, take a denominator \(q\) in (2) and replace it by the product of its rotations by the finite dual group.
This polynomial is nonzero and belongs to \(\mathbb CH'\).
It commutes with the projections onto the parts as a multiplier, so after clearing it the part is given by the ordinary Fourier restriction to \(a+H'\).
Translate back and apply the restriction hypothesis on \(\mathcal B\).

If \(a+H'\) misses \(h_j+E_j\), a character trivial on \(H'+E_j\) separates \(h_j-a\) from that subgroup and the corresponding factor acts on the part by a nonzero scalar.
Fix such choices to remove all missed cosets.
For each meeting coset choose \(r_j\in H'\) with \(a+r_j\in h_j+E_j\).
Every character \(\psi_j\) on \(H'\) trivial on \(H'\cap E_j\) extends to a character on \(H\) trivial on \(E_j\).
Define it first on \(H'+E_j\) and then adjoin generators successively, taking a root of the prescribed value at the first positive multiple returning to the preceding subgroup.
On \(z^a f_a\) the resulting factor is \(z^a\) times \(\chi_j(a)\) times the factor \(\psi_j(r_j)-R_{\psi_j}\) on \(f_a\).
Apply the primitive result in \(H'\) and translate back.
Summation proves (3).

### Finishing the transfers

Apply (1) with zero total.
By (3) each chosen summand belongs to the sum of the spaces on its pairwise intersections with the other cosets.
Transfer all these pieces to the corresponding other positions and remove the chosen one.
This operation preserves (2) for the remaining coefficients by extension and translation.
Induction on the number of positions gives the announced generation of the relation.
The rational case takes finitely supported sequences in (2).
For the full square integrable choice, the only growth restriction is that some nonzero Laurent multiple of each individual coefficient be square integrable.

The local search on 27 December 2026 UTC covered exact additive cancellation, the independent lamp construction and character substitutions on ordered expansions.
A search of external bibliographic records on periodic measurable functions and decomposition by commuting differences did not supply the coefficient-space assertion (3) with the specified polynomial multipliers.
We have not proved (3) for arbitrary measurable functions without a clearing condition.
Formula (1) does not require that condition.

## Current assessment

[Selected decision](#decision-reviewed-character-differences)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:40 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Character formula (1) with arbitrary affiliated coefficients and a square integrable total. Exact transfer of additive relations on abelian cosets for the Fourier spaces (2), and the underlying difference criterion. |
| argument | [Argument](#argument) | Isolation by commuting lamps, approximate eigenvectors and the measure limit, localization by subgroup rank, removal of factors via Laurent coefficients on a character torus, and recovery on intersections. |
| dependency | [C2041](Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Independent infinite cyclic lamps and the rational character-difference implication (6)–(7) on a free abelian group. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Faithful inclusions of subgroup affiliated algebras and compatibility of the trace. |
| dependency | [FK86 U001](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Complete finite trace measure topology with affiliated operations. |
| support | [C1934](Yin_C_A1934_v1.md#statement) | Earlier two-direction theorem on unrestricted affiliated coefficients. |
| support | [C1936](Yin_C_A1936_v1.md#statement) | Comparison with cancellation under an ordering hypothesis. |

### Decision reviewed-character-differences

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:45 |
| status | proved |
| reason | I accept the proof. Only the total must be square integrable for the character formula. The exact transfer for the prescribed coefficient spaces uses one clearing polynomial per summand, with no restriction on the intersections. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Character formula (1) with arbitrary affiliated coefficients and a square integrable total. Exact transfer of additive relations on abelian cosets for the Fourier spaces (2), and the underlying difference criterion. |
| argument | [Argument](#argument) | Isolation by commuting lamps, approximate eigenvectors and the measure limit, localization by subgroup rank, removal of factors via Laurent coefficients on a character torus, and recovery on intersections. |
| dependency | [C2041](Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Independent infinite cyclic lamps and the rational character-difference implication (6)–(7) on a free abelian group. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Faithful inclusions of subgroup affiliated algebras and compatibility of the trace. |
| dependency | [FK86 U001](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Complete finite trace measure topology with affiliated operations. |
| support | [C1934](Yin_C_A1934_v1.md#statement) | Earlier two-direction theorem on unrestricted affiliated coefficients. |
| support | [C1936](Yin_C_A1936_v1.md#statement) | Comparison with cancellation under an ordering hypothesis. |
| review | [R2026](../audits/reviews/Yin_R_A2026_v1.md#finding) | Independent review of the lamp construction and both limits, the filtration by rank, the character equation including nonsaturated subgroups and the exact transfers. |
