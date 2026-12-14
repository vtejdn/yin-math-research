---
author: Yin
---

# Coefficient recovery on solvable p-groups from a lattice on one copy

The main researcher for Yin developed this deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [S25](../strategies/Yin_S_A0025.md#comparing-the-two-evaluations) and [S32](../strategies/Yin_S_A0032.md#finite-presentations-and-the-remaining-product-question).
The [comparison of C602](Yin_C_A0602_v1.md#statement) for arbitrary groups uses the determinant bound on direct powers.
We use just one copy under a separation hypothesis on the sofic radical.
The finite estimate has no dependence on the order or exponent of the solvable \(p\)-group at fixed derived length.
In an induced representation we can isolate the part of a sum supported in a character stabilizer at a controlled loss of precision.
Within the normal \(p\)-subgroup, the stabilizer modulo the new scalar subgroup has smaller derived length.

## Statement

Let \(p\) be prime and \(S\) the intersection of kernels of all homomorphisms from a discrete group \(G\) to sofic groups.
Suppose \(S\) is locally finite.
Consider homomorphisms
\[
                        \alpha:S\longrightarrow T                       \tag{1}
\]
where \(T\) is locally finite with a normal solvable \(p\)-subgroup \(P\), every finite subgroup of \(T\) acts by conjugation on \(P\) through a \(p\)-group, and \(v_p(|E|)\) is bounded over the finite subgroups \(E\) of \(Q=T/P\).
Here finite generation implies finiteness in a locally finite group, and a \(p\)-group has only elements of \(p\)-power order.
Neither the derived length of \(P\) nor the bound for \(Q\) has to be uniform across maps.
Direct products \(T=P\times Q\) with these bounds qualify.

Use \(D(G)\) for nonnegativity of the omitted-zero logarithmic determinant on square matrices over \(\mathbb ZG\) in the regular trace summed on the diagonal.
Assume **only \(D(G)\) among the determinant bounds on powers**.
Use the [homomorphism of C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse)
\[
 \theta_G:R_p(G)\longrightarrow L^0(\mathcal N(G)),\qquad
 R_p(G)\subseteq\varprojlim_j(\mathbb Z/p^j\mathbb Z)G.
\]
It evaluates the expressions \(BA^{-1}C\) in the affiliated algebra, where \(A\) is an integral group-ring matrix invertible modulo \(p\) and \(B,C\) are an integral row and column.

For \(x=\sum x_g g\in\ker\theta_G\) we have
\[
                 \sum_{\substack{s\in S\\\alpha(s)=y}}x_{ts}=0
             \qquad(t\in G,\ \alpha\text{ as in (1)},\ y\in T).
                                                                         \tag{2}
\]
**If the maps (1) separate points of \(S\), then \(\theta_G\) is injective.**
For example this holds for a locally finite residually solvable \(p\)-group \(S\) and for a locally finite residually finite \(S\).
The latter case also follows directly from [C604 (3)](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups).
Under separation, the [bordered comparison of C582 (3)](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) holds at \(p\).
This does not settle the comparison from \(D(G)\) alone for arbitrary groups or the lower bounds of A0006.

### The algebraic assertion

Use \(v(p)=1\) and \(v(0)=+\infty\).
Let \(N(j)\) be nondecreasing positive integers with
\[
                    \sum_{j\ge1}\frac{1}{1+\log_p(1+N(j))}=\infty.      \tag{3}
\]
For \(b\in\mathbb Z_p H\) on a finite group \(H\), put \(n_b(j)=\#\{h:v(b_h)<j\}\).
Fix a positive integer \(a\) and nonnegative integers \(d,c\).
There is an integer \(k_d(a)\), depending only on \(p,N,c,d,a\), with the following property.
Let \(H\) be finite with a normal \(p\)-subgroup \(L\) of derived length at most \(d\), with conjugation on \(L\) through a \(p\)-group and \(v_p([H:L])\le c\).
If \(n_b(j)\le N(j)\) for every \(j\), then
\[
 \left.
 \begin{gathered}
     k\ge k_d(a),\\
     \mathbb Z_p H[p^{-k}b]\text{ has bounded coefficients in }\mathbb Q_p H
 \end{gathered}
 \right\}
       \quad\Longrightarrow\quad v(b_h)\ge a\quad(h\in H).               \tag{4}
\]
The algebra notation means generation by the group algebra and the single element \(p^{-k}b\).
Boundedness requires a common lower bound for all coefficient valuations in that algebra, allowed to depend on \(H,b,k\).
No diagonal copies of the element occur in (4).

The divergence in (3) is sharp even with \(d=1,c=0,a=1\) if the support bound is required only from some fixed precision onward.
For a convergent sum one can choose a **single** nondecreasing envelope agreeing eventually with \(N\) and examples with this envelope at arbitrarily large \(k\) violating the conclusion.

## Argument

### Character selection and the induction assertion

Use the compatible fields \(K_m=\mathbb Q_p(\zeta_{p^m})\) and their valuation rings \(O_m\) as in [C597](Yin_C_A0597_v1.md#valuations-and-distributed-zeros).
Let \(\Gamma\) be the union of the groups of \(p\)-power roots of unity.
We use the following [selection of C601 (5)](Yin_C_A0601_v1.md#a-cost-independent-of-the-finite-group) for each positive integer \(l\).
For a finite family \(b_i\) in one \(O_m\) with the count bound \(N\), and any map \(u\) of the index set into a finite abelian \(p\)-group, we can take
\[
   W(y)=\sum_j c_j\psi_j(y),\qquad W(1)=1,\qquad v(c_j)\ge-D(l),
       \qquad v(b_i W(u(i)))\ge l\quad(u(i)\ne1).                       \tag{5}
\]
Here the \(\psi_j\) are characters into \(\Gamma\) and the coefficients belong to one finite level, with \(D(l)\) an integer depending only on \(p,N,l\).
Indeed apply that result with \(p^{\lfloor v(b_i)\rfloor}\) in place of each nonzero coefficient and with zeros unchanged.
The counts at integer precisions agree, and restoring each coefficient can only increase the valuation in the last inequality.
Put \(f(l)=l+D(l)\) and set
\[
                 k_0(a)=a+c,\qquad
                 k_d(a)=f\big(k_{d-1}(f(a))\big)\quad(d\ge1).           \tag{6}
\]

We use a version of (4) with a prescribed central character.
Take finite \(H\) and a normal \(p\)-subgroup \(L\) with the conjugation and index conditions of (4).
For \(Z\le L\) central in \(H\) and a character \(\chi:Z\to\Gamma\), require only that \(L/Z\) have derived length at most \(d\).
Choose representatives \(r\) of \(H/Z\), including the identity, and take a sum
\[
                         b=\sum_r b_r r,\qquad b_r\in O_m ,
\]
with the same count bound.
Suppose that at every sufficiently large field level \(n\), each finite dimensional representation \(\rho\) of \(H\) over \(K_n\) with \(Z\) acting by \(\chi\) admits a full \(O_n\)-lattice stable under the group and under \(p^{-k}\rho(b)\).
Then \(k\ge k_d(a)\) implies \(v(b_r)\ge a\) for every representative.

Here a full lattice is an \(O_n\)-module between two scalar multiples of the coordinate lattice in any basis.
It has a basis by successive projection to one coordinate, lifting a generator of smallest valuation and continuing on the kernel, since valuations in \(K_n\) are discrete.
Its intersection with a linear subspace is a full lattice there, as is seen by starting with a basis adapted to the subspace.
The hypothesis follows for (4) by taking \(Z\) trivial and applying the bounded algebra to a coordinate lattice, then taking the \(O_n\)-span.
The span is bounded because each image is a combination of the finitely many group matrices with uniformly bounded coefficients.
It contains the original lattice and is stable by multiplication.
Changing representatives in the central character assertion merely multiplies coefficients by values of \(\chi\).
Left translating the sum by any group element and collecting with these representatives preserves the hypotheses and permutes the coefficients up to these units.
Thus we need only recover \(b_1\).

If \(L=Z\), take the representation induced from \(\chi\) on \(Z\), using the induction formula below with \(I=Z\).
Representatives outside \(Z\) act without fixed cosets, and \(Z\) acts by the given character.
In a stable lattice basis the trace of \(p^{-k}\rho(b)\) is integral.
It is \(p^{-k}[H:L]b_1\), which gives the claim for \(d=0\) and for any larger \(d\) when \(L=Z\).

### Passing to a character stabilizer

For \(d\ge1\) and \(L/Z\) nontrivial, pass to \(H/\ker\chi\) and the images of \(L,Z\).
The action still factors through a \(p\)-group and the index stays the same.
Representatives correspond and every representation being tested lifts to the original group.
Hence we may assume \(\chi\) faithful.
Let \(A/Z\) be the last nontrivial term in the derived series of \(L/Z\).
It is abelian and \(L/A\) has derived length at most \(d-1\).
The subgroup \(A\) is normal in \(H\) since the derived series is preserved by automorphisms.
Choose \(B\) maximal among abelian subgroups normal in \(H\) between \(Z\) and \(A\).
Then
\[
                                C_A(B)=B .
\]
Indeed if \(C_A(B)/B\) is nontrivial, this normal subgroup of \(H/B\) has a nonidentity coset fixed under conjugation by \(H\).
The number of fixed points is divisible by \(p\), since the action on \(L\) factors through a \(p\)-group and thus all orbit sizes greater than one are divisible by \(p\), as in [Hungerford, II.5.1](../literature/pdf/Hun74.pdf#page=119).
A representative of this coset together with \(B\) generates a larger normal abelian subgroup in \(A\).

Let \(\lambda:B\to\Gamma\) be any extension of \(\chi\), which exists by [extension into the divisible group of roots](../audits/literature/Hun74/Yin_U003.md#proof-audit).
Put
\[
                I=\{g\in H:\lambda(g^{-1}tg)=\lambda(t)
                                      \text{ for every }t\in B\}.
\]
It contains \(B\).
For \(g\in A\cap I\), the commutators \(g^{-1}tg t^{-1}\) lie in \(Z\), where \(\lambda\) is faithful, and have character value one.
It follows that \(A\cap I=C_A(B)=B\).
Thus \((I\cap L)/B\) embeds in \(L/A\) and has derived length at most \(d-1\).
In \(I/\ker\lambda\) the subgroup \(B/\ker\lambda\) is central by the definition of \(I\).
The normal \(p\)-subgroup \((I\cap L)/\ker\lambda\) still has conjugation action through a \(p\)-group.
Its index is \([I:I\cap L]\), dividing \([H:L]\) by the inclusion of \(I/(I\cap L)\) in \(H/L\).

Use representatives \(h\) of \(I/B\) and \(s\) of \(B/Z\) containing the identities, with the representatives of \(H/Z\) inside \(I\) chosen to be \(hs\).
Write
\[
                       b'_h=\sum_s b_{hs}\lambda(s),\qquad
                       b'=\sum_h b'_h h.                    \tag{7}
\]
The counts for \(b'\) satisfy the same envelope, since each coefficient of valuation less than \(j\) uses at least one such original term and those lists are disjoint.
Put \(l=k_{d-1}(f(a))\), so that \(k\ge f(l)\).
We show that the lattice hypothesis for \(b'\) holds at precision \(l\) with the new central character.

Take a representation \(\sigma\) of \(I\) on \(V\) with \(B\) acting by \(\lambda\), over a sufficiently large \(K_n\).
Induce it to \(H\).
Explicitly use one copy \(wV\) for each representative \(w\) of \(H/I\), including \(1\), with
\[
           g(wv)=w'\sigma(w'^{-1}gw)v\quad\text{when }gwI=w'I .
\]
This is a representation \(\rho\) by multiplication of the indicated factors in \(I\).
It has the required scalar action of \(Z\) by centrality.
Let \(\Lambda\) be a stable lattice for the group and \(p^{-k}\rho(b)\).
On \(\rho(r)V\) the action of \(t\in B\) is scalar by \(\lambda(r^{-1}tr)\).
Apply (5) at precision \(l\) to the map
\[
       u(r)=\big(\lambda(r^{-1}tr)/\lambda(t)\big)_{t\in B}
                              \in (\operatorname{im}\lambda)^B .
\]
It has identity value exactly for \(r\in I\).
Each character of this product is a monomial in its coordinates since each factor is cyclic.
Consequently \(\psi_j(u(r))=\lambda(t_j)^{-1}\lambda(r^{-1}t_j r)\) for a single \(t_j\in B\), by multiplying the corresponding powers of elements of \(B\).
All scalar data of the filter are available for large enough \(n\), independently of \(\sigma\).

On \(\Lambda\cap V\), the operator
\[
             \Big(\sum_j p^{k-l}c_j\lambda(t_j)^{-1}\rho(t_j)\Big)
                                 p^{-k}\rho(b)
               =p^{-l}\sum_r b_r W(u(r))\rho(r)              \tag{8}
\]
takes values in \(\Lambda\), since the prefactors on the left are integral.
The equality of the two operators in (8) is asserted on \(V\) only.
All terms on the right with \(r\notin I\) separately preserve \(\Lambda\) by (5), so we can subtract them.
The remainder sends \(\Lambda\cap V\) into itself and there acts as \(p^{-l}\sigma(b')\) by (7).
This intersection is also stable under \(I\).
All representations needed for the quotient by \(\ker\lambda\) are covered this way, proving the lattice hypothesis.

By induction at target precision \(f(a)\) we have
\[
                             v\Big(\sum_s b_s\lambda(s)\Big)\ge f(a).
\]
We use the same representatives \(s\) and the same coefficients on \(B\) for every choice of \(\lambda\).
The displayed inequality holds for every extension \(\lambda=\lambda_0\psi\) of \(\chi\), with fixed extension \(\lambda_0\) and arbitrary character \(\psi\) of \(B/Z\).
Apply (5) on \(B/Z\) to the coefficients \(b_s\lambda_0(s)\) with \(u(s)=sZ\) at precision \(a\).
The weighted sum using \(W\) has valuation at least \(f(a)-D(a)=a\) by the displayed inequality.
All nonidentity terms have valuation at least \(a\) by (5), leaving \(v(b_1)\ge a\).
This proves the induction and (4).

### Sharpness and the passage to the radical

For a convergent sum in (3), take the [integer family on two Prüfer groups of C606](Yin_C_A0606_v1.md#statement) with identity coefficient one and all Fourier values zero.
Increase the initial part of \(N\) if needed by taking the maximum with its count sequence.
By [C606 (3)](Yin_C_A0606_v1.md#a-criterion-for-the-finite-tests) it satisfies the simultaneous bounds, in particular the one with no extra coordinates.
At each precision \(k\) take a finite subgroup containing the support modulo \(p^k\).
The restricted family therefore satisfies the boundedness in (4), with \(H=L\), and retains the identity coefficient.
This proves the sharpness assertion.

For (2) put \(a_s=x_{ts}\) on \(S\).
The [support estimate of C597 (7)](Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) provides an exponential envelope \(N\) for the counts, which satisfies (3).
Take \(d,c\) from a fixed map (1) and choose \(k\ge k_d(a)\) before choosing the finite subgroup.
Let \(F\le S\) be finite containing the support of \(a_s\) modulo \(p^k\), and set \(z=\sum_{s\in F}a_s s\).
By [C604 (1)–(2)](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) the algebra \(\mathbb Z_p F[p^{-k}z]\) has bounded coefficients.
Indeed an integral lift of \(t^{-1}x\) modulo \(p^k\) can be taken with restriction to \(S\) supported on \(F\).
After division by \(p^k\) that restriction belongs to \(\mathcal A_S\cap\mathbb Q F\) of C604.
The \(\mathbb Z_p\)-span of the intersection is a bounded algebra by (2) there for the identity map, and adjusting the lift adds an element of \(\mathbb Z_p F\).

Take \(H=\alpha(F)\) and \(L=H\cap P\).
The finite quotient \(H/L\) embeds in \(Q\), so the data meet the conditions of (4).
The image of the bounded algebra under \(\alpha\) is bounded, since the map sums coefficients.
It contains \(\mathbb Z_p H\) and \(p^{-k}\alpha(z)\).
Also \(\alpha(z)\) satisfies the counts since each fibre of valuation less than \(j\) contains a term with valuation less than \(j\).
Consequently (4) gives \(v(\alpha(z)_y)\ge a\).
All omitted terms have valuation at least \(k\ge a\), and the fibre sums converge unconditionally by finiteness of the counts.
Letting \(a\) grow proves (2).

The target class of (1) is closed under finite direct products by taking the product of the normal subgroups.
The bound for the quotient can be taken to be the sum of the individual bounds, since each finite subgroup embeds in the product of its projections.
Thus separation of points implies simultaneous separation of each finite list.
A nonzero \(x_t\) would be isolated modulo \(p^{1+v(x_t)}\) in (2) at \(y=1\) by separating the identity from every other visible label in that coset.
This contradiction proves injectivity.
The [bordered argument of C587](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) gives the stated comparison.

## Current assessment

[Selected decision](#decision-reviewed-one-copy-lattices)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T13:46 |
| status | open |
| reason | Character selection on a single induced representation controls the stabilizer with bounded loss. The induction, its sharpness for general coefficient families and its use on the sofic radical await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fibre sums for (1), injectivity under separation, the comparison, the finite bound (4) and its sharpness for an eventual count envelope. |
| argument | [Argument](#argument) | Whole proof including (5)–(8), central characters and bounded lattices at each step of the induction, and passage from finite images to (2). |
| dependency | [C601](Yin_C_A0601_v1.md#a-cost-independent-of-the-finite-group) | Uniform character selection (5) there, extended here to coefficients in finite cyclotomic valuation rings. |
| dependency | [C597](Yin_C_A0597_v1.md#valuations-and-distributed-zeros) | Compatible cyclotomic fields, valuations, and [the exponential count bound (7)](Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup). |
| dependency | [Hun74](../audits/literature/Hun74/Yin_U003.md#proof-audit) | IV.3.9 for extension of a character on the central subgroup to the normal abelian subgroup. |
| dependency | [C606](Yin_C_A0606_v1.md#a-criterion-for-the-finite-tests) | The integer family in the convergent case and the simultaneous boundedness from vanishing Fourier values. |
| dependency | [C604](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | (1) and (2) on the radical for a single copy. |
| dependency | [C587](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) | Evaluation homomorphism and implication from injectivity to the bordered comparison. |
| support | [Hun74, II.5.1](../literature/pdf/Hun74.pdf#page=119) | Fixed-point count for a finite p-group, p. 93, with proof included. |
| support | [C602](Yin_C_A0602_v1.md#statement) | The comparison without separation assumptions under determinant bounds on all powers. |

### Decision reviewed-one-copy-lattices

| Field | Value |
| --- | --- |
| date | 2026-12-14T13:54 |
| status | proved |
| reason | Using the induced representation at each character stabilizer preserves a full lattice after the first precision loss. The second loss recovers the individual coefficients. The bound is uniform at fixed derived length and index valuation, which suffices for the images of the radical. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fibre sums for (1), injectivity under separation, the comparison, the finite bound (4) and its sharpness for an eventual count envelope. |
| argument | [Argument](#argument) | Whole proof including (5)–(8), central characters and bounded lattices at each step of the induction, and passage from finite images to (2). |
| dependency | [C601](Yin_C_A0601_v1.md#a-cost-independent-of-the-finite-group) | Uniform character selection (5) there, extended here to coefficients in finite cyclotomic valuation rings. |
| dependency | [C597](Yin_C_A0597_v1.md#valuations-and-distributed-zeros) | Compatible cyclotomic fields, valuations, and [the exponential count bound (7)](Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup). |
| dependency | [Hun74](../audits/literature/Hun74/Yin_U003.md#proof-audit) | IV.3.9 for extension of a character on the central subgroup to the normal abelian subgroup. |
| dependency | [C606](Yin_C_A0606_v1.md#a-criterion-for-the-finite-tests) | The integer family in the convergent case and the simultaneous boundedness from vanishing Fourier values. |
| dependency | [C604](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | (1) and (2) on the radical for a single copy. |
| dependency | [C587](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) | Evaluation homomorphism and implication from injectivity to the bordered comparison. |
| support | [Hun74, II.5.1](../literature/pdf/Hun74.pdf#page=119) | Fixed-point count for a finite p-group, p. 93, with proof included. |
| support | [C602](Yin_C_A0602_v1.md#statement) | The comparison without separation assumptions under determinant bounds on all powers. |
| support | [Rob96](../literature/pdf/Rob96.pdf#page=146) | Second edition, §5.2.3, p. 129, for the analogous centralizer argument for nilpotent groups, compared in R562. |
| review | [Independent finding R562](../audits/reviews/Yin_R_A0562_v1.md#finding) | Whole proof of (1)–(8), central characters and simultaneous precision choices, sharpness for the eventual envelope and the application on a single group. |
