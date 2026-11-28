---
author: Yin
---

# Simultaneous positive relative returns on a nonabelian intersection

## Statement

There is a finitely generated torsion-free group satisfying complex strong Atiyah integrality, an ordered marking and a known relator equal to its maximal root, with the following properties.
Two bounded orthonormal endpoint vectors have the complementary half-trace translation spans of a size-two system.
Their diagonal difference is an actual finite-rank commutator.
Their two complete first-translate relation matrices have the nonabelian free group of rank three as the intersection of the loop-label groups and admit an identical open-path label already in the original group.
This label survives as a coincidence under every finite-quotient test.
After subtracting the identity coefficients already present in the one-relator reference group, the finite matrix sums in [the joint two-direction return test](Yin_C_A0361_v1.md#statement) dominate \((1/2-e^{-3})I_2\) on both sides at the same order \(m=58947\).
They pass the witness-dependent positive lower bound in that test.
The opposite-path trace of [the mixed scalar test](Yin_C_A0360_v1.md#a-finite-signed-return-beyond-the-cover) likewise has relative real mass greater than \(1/5\) at this order.
The example tests what the grouped signed sums can establish by themselves.
Its off-diagonal rank-one operators have no finite-rank commutator witnesses and it fails the half-support conditions on the compressed anchor columns of a complete system.

## An actual diagonal commutator and the two sets of paths

Take \(G=F(a,b,t)\rtimes\langle c\rangle\) with \(c\) of infinite order acting by the automorphism fixing \(a,b\) and sending \(t\) to \(t^{-1}\).
Thus \(G\) is torsion-free and is an extension of a free group by an elementary amenable group.
It lies in Linnell's class and has complex matrix integrality and scalar injectivity. [Linnell's theorem](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems)
In addition to \(a,b,t,c\), mark
\[
            d_j=cj,\quad l_j=jc^{-1}\quad(j=a,b,t),\qquad k=c^{-1}.
\]
These are distinct elements.
Use \(S_0\) for the marking enlarged by the identity.
In the free group on the eleven marking positions take the relator \(r=d_b(cb)^{-1}\).
It is primitive, since replacing \(d_b\) by \(r\) preserves a free basis.
The marked quotient \(H\) by its normal closure is free on the ten other positions.

Set \(p=\mathbf1_{\{\operatorname{Im}z>0\}}(t)\).
This is a projection of regular trace \(1/2\) since \(t\) has infinite order and its regular law is Haar.
Conjugation by \(c\) sends \(p\) to \(1-p\).
Let \(x_1=y_1=\sqrt2 p,\ x_2=y_2=-\sqrt2 p k\), the entries of the row \(\mathbf v\), and let \(\mathbf w=\mathbf v^*\).
Their right supports are respectively \(p,1-p\), so their closed left-translation spans are \(L^2(\mathcal N(G))p\) and \(L^2(\mathcal N(G))(1-p)\).
The products \(x_i y_j^*=\delta_{ij}2p\) give biorthogonality.
With \(P_e\) the projection onto the identity vector and \(\rho_c\) right translation,
\[
 E_{11}-E_{22}=2 L_p[\rho_c,\rho_c^{-1}P_e] L_p
              =[\rho_c,2 L_p\rho_c^{-1}P_e L_p],
\]
because the left multiplier \(L_p\) commutes with \(\rho_c\).
The witness has first leg in the span of \(\mathbf v\) and second leg in the span of \(\mathbf w\).

On the \(\mathbf v\)-side the full first-list relations arise by identifying \(g\) with \(k(cg)\) when \(g,cg\in S_0\).
Indeed left multiplication by \(p\) is injective on the complex group ring because each nonzero group-ring element \(u\) is an affiliated unit and \(pu=0\) would force \(p=0\).
The two individual lists thus contain no internal dependencies and have exactly the indicated common labels.
Likewise on the \(\mathbf w\)-side the relation rows are \((g,gk)\) for \(g,gk\in S_0\), since right multiplication by \(p\) preserves linear independence on the group ring.
To enumerate the pairs, use the normal form \(u c^j\) with \(u\in F(a,b,t)\).
Left multiplication by \(c\) replaces \(u\) by its image under the specified automorphism and increases \(j\) by one, while right multiplication by \(k\) preserves \(u\) and decreases \(j\) by one.
Add the first relation to the next three on each side, retaining the remaining three monomial pairs.
The two resulting bases give
\[
 A=\begin{pmatrix}
  1&1+a&1+b&1+t& k&l_a&l_b\\
  c&c+d_a&c+d_b&c+d_t&1&a&b
 \end{pmatrix},\qquad
 B=\begin{pmatrix}
 1&k\\ 1+a&k+l_a\\ 1+b&k+l_b\\1+t&k+l_t\\c&1\\d_a&a\\d_b&b
 \end{pmatrix}.
\]
In \(G\), the second row of \(A\) equals \(c\) times its first row, and the second column of \(B\) equals its first column times \(k\).
Already on the formal marking we have \(e_1 B_{1,\bullet}-A_{\bullet,5}e_2^{\mathsf T}=e_1e_1^{\mathsf T}-e_2e_2^{\mathsf T}\).

In the [oriented graphs](Yin_C_A0359_v1.md#statement) the loop-label groups at anchor one on both sides are exactly \(I=\langle a,b,t\rangle\).
Parallel edges with labels \(1,j\) give the three generators or their inverses.
For the reverse containment, use vertex potentials \(1,c\) on the two rows of \(A\), and \(1\) on the first four columns.
Choose the potentials on the last three columns to be the inverses of their first-row labels.
Every edge from vertex \(v\) to vertex \(w\) has label in \(p_v I p_w^{-1}\) with these potentials \(p_v,p_w\).
For \(B\), use \(1,c\) on its two columns, \(1\) on its first four rows and the corresponding first-column labels on its last three rows.
The same telescoping proves the upper containment for \(B\).
The path through the first column of \(A\) and the path through the first row of \(B\) each has label \(k\) from anchor one to anchor two.
The two open-path sets thus coincide with \(Ik\), and \(I=F(a,b,t)\) has infinite conjugacy classes away from the identity.

## A common order in the two marked groups

Over \(G\) the projections onto \(\ker A^*\) and \(\ker B\) coincide:
\[
       P=Q=\tfrac12\begin{pmatrix}1&-k\\-c&1\end{pmatrix},
       \qquad \mathbb E_G(P)=I_2/2 .
\]
For the column \(u=(1,c)^{\mathsf T}\), one has \(u^*u=2\) and \(AA^*\ge uu^*=2(I-P)\), since \(u\) is the first column.
The same bound for \(B^*B\) follows from its first row \((1,k)\).

Over \(H\), for \(\xi=(u,v)^{\mathsf T}\) put \(w=A^*\xi\).
Its first component is \(w_0=u+c^*v\).
Subtracting \((1+j)^*w_0\) from the component for \(j=a,t\) gives \((d_j-cj)^*v\).
The two differences together have norm at most \(3\|w\|\), by the triangle inequality and \(\|(1+j)^*\|\le2\) on each of the two coordinates.
The elements \(d_a(ca)^{-1}, d_t(ct)^{-1}\) freely generate because the substitution of each of these for its own independent letter is a free-basis change in \(H\).
In the regular representation the sum of their two squared displacements bounds \((4-2\sqrt3)\|v\|^2\) below, as follows from the four-regular tree adjacency estimate. [Free pair displacement estimate](Yin_C_A0323_v4.md#a-uniform-test-on-a-free-pair)
These displacement norms are exactly the norms of the two differences just obtained.
Hence \(\|v\|\le 3\|w\|/(\sqrt3-1)\) and \(\|u\|\le\|w\|+\|v\|\), giving \(\|\xi\|\le7\|w\|\).
For \(w=B\xi\) the first component is \(u+kv\), so subtracting \((1+j)w_0\) at \(j=a,t\) gives \((l_j-jk)v\).
The free pair \((ak)^{-1}l_a,(tk)^{-1}l_t\) gives the same bound.
Thus \(AA^*, B^*B\ge I_2/49\) at \(H\).

For both pencils take \(L=401\), larger than \(20^2\), where 20 bounds the sum of numerical coefficient norms by counting all monomial occurrences in either matrix.
At \(m=3\cdot 49L=58947\), the reference norms of \(P_m=(I-AA^*/L)^m,\ Q_m=(I-B^*B/L)^m\) are at most \(e^{-3}\).
Over \(G\) each heat polynomial dominates \(P\).
Consequently both numerical matrices \(\mathbb E_G(P_m)-\mathbb E_H(P_m)\) and \(\mathbb E_G(Q_m)-\mathbb E_H(Q_m)\) dominate \((1/2-e^{-3})I_2\).
These differences exactly collect the extra relations after reduction in \(H\).
Strict positivity on both sides already occurs at order two, before the reference stopping threshold.
The first moments of \(AA^*,B^*B\) are \(10I_2\) in both groups.
For \(G\), the nontrivial scalar Gram entry of the outer factorization is \(T=10+a+a^{-1}+b+b^{-1}+t+t^{-1}\), with \(\tau(T^2)=106\).
Hence \(\mathbb E_G((AA^*)^2)=\mathbb E_G((B^*B)^2)=212I_2\), using the column \(u=(1,c)^{\mathsf T}\), \(u^*u=2\), and the vanishing of the mixed trace between \(c\) and \(\mathbb C I\).
In \(H\) the diagonal entries in both Gram matrices have coefficient \(10\) at the identity and six distinct coefficients of value one.
The upper off-diagonal entries there are
\[
\begin{split}
 (AA^*)_{12}&=c^{-1}+\sum_{j=a,b,t}(1+j)(c^{-1}+d_j^{-1})+k+l_a a^{-1}+l_b b^{-1},\\
 (B^*B)_{12}&=k+\sum_{j=a,b,t}(1+j^{-1})(k+l_j)+c^{-1}+d_a^{-1}a+d_b^{-1}b .
\end{split}
\]
After \(d_b=cb\) the first has multiplicity five at \(c^{-1}\) and eleven other unit coefficients, while the second has multiplicity four at \(k\) and twelve other unit coefficients, by free reduction.
The mixed trace of an even diagonal and an odd off-diagonal entry vanishes for the marking sign odd on \(c,k,d_j,l_j\) and even on \(a,b,t\).
Thus the two second-moment matrices on \(H\) are \((106+36)I_2\) and \((106+28)I_2\), respectively.
The two extra heat matrices at order two are exactly \(70I_2/L^2\) and \(78I_2/L^2\).
For the endpoint construction on either side the dual Gram is \(Z=4I_2\), because \(\mathbf v\mathbf v^*=\mathbf w^*\mathbf w=4p\) and the vectors are orthonormal and lie in the left range of \(p\).
Thus the numerical reference cutoff \(1/8\) in the two-direction test is passed at the exhibited time.

For the two opposite paths use the mixed coefficients from the \((1,2)\) entry of \(P_{2m}\) and the \((2,1)\) entry of \(Q_{2m}\).
On \(G\) their product has trace within \(2e^{-4m/L}\) of \(\tau(P_{12}P_{21})=1/4\), since both heat operators approximate \(P\) to within \(e^{-4m/L}\) at time \(2m\).
On \(H\) the absolute mixed trace is at most \(e^{-12}\).
Their relative real trace is therefore greater than \(1/5\).
For the finite reference stopping test on the mixed trace, the Hilbert--Schmidt norms of the two multipliers in the displayed diagonal identity sum to two.
The bounded normalization \(Z_0=\mathbf w\mathbf v\) has \(\|Z_0\|_2^2=8\), and each reference compressed anchor product has norm at most \(e^{-6}\) in regular \(L^2\).
So \(2L/(2m+1)+e^{-12}<1/64\), the threshold for this witness normalization.

Finally the two off-diagonal operators are ordinary rank one, which [the fixed-group criterion](Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) excludes from the boundary for this \(G\).
In the actual first-translate pencils \(P e_1,P e_2\) have full scalar right supports, although the original endpoint vectors have complementary half supports.
Their vertical stack and its adjoint consequently both have regular rank one, giving both full stacked rank increments in the [affine test](Yin_C_A0358_v1.md#reconstructing-scalar-matrix-units-on-the-same-group).
The nonzero off-diagonal compressions \(P e_i e_j^* P\) for \(i\ne j\) prevent the corresponding formal constant identities.
Thus the example realizes the stated relative endpoint inequalities, the nonabelian common path group and the diagonal difference, while the off-diagonal equations still give additional constraints in the open problem.

## Assessment history

### Decision both-positive-matrices-on-the-free-by-cyclic-example

| Field | Value |
| --- | --- |
| date | 2026-11-28T14:28 |
| status | proved |
| reason | The finite coefficient counts and the free displacement estimate give explicit positive returns on both sides of an actual diagonal commutator. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The finite coefficient counts and the free displacement estimate give explicit positive returns on both sides of an actual diagonal commutator. |
| argument | [An actual diagonal commutator and the two sets of paths](#an-actual-diagonal-commutator-and-the-two-sets-of-paths) | The marking, full first-translate lists, group structure, and common open coset. |
| argument | [A common order in the two marked groups](#a-common-order-in-the-two-marked-groups) | Finite moments, lower bounds, ranks and the missing off-diagonal equations. |
| dependency | [Two dual columns and the finite matrix bound](Yin_C_A0361_v1.md#two-dual-columns-and-the-finite-matrix-bound) | Witness-dependent matrix cutoff. |
| dependency | [A finite signed return beyond the cover](Yin_C_A0360_v1.md#a-finite-signed-return-beyond-the-cover) | The separate mixed-path cutoff. |
| dependency | [A uniform test on a free pair](Yin_C_A0323_v4.md#a-uniform-test-on-a-free-pair) | Displacement estimate in the regular representation. |
| dependency | [Reconstructing scalar matrix units on the same group](Yin_C_A0358_v1.md#reconstructing-scalar-matrix-units-on-the-same-group) | Original stacked increments and formal identities. |
| dependency | [Separating the ranges and excluding rank one](Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) | The fixed-group rank-one obstruction. |
| dependency | [Linnell's theorem](../audits/literature/Lin93/Yin_U001.md#lin93-u001) | Complex strong Atiyah integrality for the free-by-cyclic group. |
| review | [Both positive matrices on the free-by-cyclic example](../audits/reviews/Yin_R_A0247_v1.md#both-positive-matrices-on-the-free-by-cyclic-example) | Independent review of the fixed proof and its used interfaces. |

## Current assessment

[Selected decision](#decision-both-positive-matrices-on-the-free-by-cyclic-example)
