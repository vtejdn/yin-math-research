---
author: Yin
---

# A common plane forces a persistent involution in a signed Gram string

I obtained this restriction for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
In the smallest remaining case of [C2304](Yin_C_A2304_v1.md#three-columns), the plane is fixed across many levels.
Its stabilizer determines one of the involutions even as the element of order four changes.

## Statement

### Stabilizers

Let \(K\) be a torsion-free abelian normal subgroup of \(H\) in a torsion-free group \(G\).
Write \(\Gamma=H/K\), \(F=\operatorname{Frac}(\mathbb Q K)\), and let \(\mathcal M\) be any unital left module over the ring \(\mathscr L_G\) of affiliated operators with integrable positive logarithm.
Use the regular representation.
Then \(F\) acts on \(\mathcal M\), and \(\Gamma\) acts on its \(F\)-subspaces since \(H\) normalizes \(F\) and \(K\) acts by scalars.
For an \(F\)-subspace \(Z\) of dimension \(0<n<\infty\) put \(S=\operatorname{Stab}_\Gamma Z\).

1. Every element of \(S\) has finite order dividing \(n\), and every finite subgroup of \(S\) has order dividing \(n\).
2. If \(K\) has finite rational rank, \(S\) is finite of order dividing \(n\).
   The same conclusion holds for arbitrary \(K\) if \(n=2\) or \(4\).
   In particular a plane admits at most one nonidentity stabilizer, and if an element of order four stabilizes a four-dimensional space it generates the whole stabilizer.

### Consequences at three columns

Use the abelian three-column setting of [C2304](Yin_C_A2304_v1.md#three-columns) in an infinite signed Gram string of [C2074](Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step).
Take \(H=H_{j_0}\) at the first selected level and \(H_\infty=\bigcap_i H_i\) as in [C2242](Yin_C_A2242_v1.md#two-moving-labels).
Retain a fixed order for the two coefficient blocks on a subsequence so that \(g_j K=u_j\) has order four and \(h_j K=v_j\) satisfies \(v_j^4\ne1\).
There are at most two such orders to consider.
Put
\[
                       a_j=u_j^2,\qquad z_j=u_j v_j .
\]
Use \(W,Y,U_j,V_j,p,e_j,t_0,q_{0,j},b_{0,j}\) as in C2304, so \(W\) and \(Y\) are fixed in this order.

* If \(K\) has finite rational rank, then \(e_j>0\) eventually.
  If also \(H_\infty\) is normal in \(H\), then \(z_j Y\ne Y\) eventually, hence \(q_{0,j}\ge b_{0,j}+2\ge t_0+3\).
* For **arbitrary rational rank**, suppose case I at \(p=3\) occurs on infinitely many of these indices.
  Restrict to those indices.
  Then \(z_j=z\) is constant, with \(1\ne z\in H_\infty/K\).
  The normal closure of \(H_\infty\) in each of these \(H_j\) has index at most four.
  In particular \(H_\infty\) cannot be normal in any of them or in \(H\).
* In this same case the \(a_j\) are pairwise distinct.
  No two of the involutions in \(\{z\}\cup\{a_j\}\) commute.
  For \(D_j=W\cap a_j W\) we have
  \[
        \dim_F D_j=2,\qquad
        U_j=W+a_j W=Y\oplus a_j Y,\qquad U_i\cap U_j=W\quad(i\ne j).
  \]
  The planes \(D_j\) and \(Y\) are all distinct.
  If \(P_1,P_2\) are two of them with stabilizing involutions \(c_1,c_2\), and \(0\ne x\in P_1\cap P_2\), then
  \[
                       W=F x\oplus F c_1 x\oplus F c_2 x .           \tag{1}
  \]
  In vector formulas with a quotient element choose any lift to \(H\).
  Changing the lift preserves the indicated lines.

Consequently, when \(H_\infty\) is normal in \(H\), at \(p=3\) only case II can occur beyond finitely many indices.
This forces \(k\ge5\).
In particular the entire three-column setting with abelian \(K\) and normal \(H_\infty\) is excluded at width \(k=4\), where \(p=3\) is necessary.
The conclusion requires no finite-rank hypothesis on \(K\).
It leaves open the case of a nonnormal intersection with a persistent involution, case II at larger widths, and the general determinant problem.

## Argument

### Finite subgroups acting on a finite-dimensional space

By [C513](Yin_C_A0513_v1.md#statement), \(F\) is a subfield of \(\mathscr L_G\), since \(K\) is locally indicable.
For \(s\in H\) with \(sK\) of infinite order, \(L=\langle K,s\rangle\) is also locally indicable.
Indeed each nontrivial finitely generated subgroup has infinite cyclic image modulo \(K\) or is torsion-free abelian.
If \(sK\in S\), the first \(n+1\) powers acting on any nonzero vector in \(Z\) yield an \(F\)-linear dependence.
Clear left denominators to get a nonzero scalar of \(\mathbb Q L\) annihilating the vector, since the cosets are distinct.
By C513 this scalar is injective with finite logarithm and is a unit of \(\mathscr L_G\), which is impossible.

For a finite subgroup \(B\le S\), take its preimage \(L\) in \(H\).
Use [Kropholler, Linnell and Moody, Theorem 1.4](../audits/literature/KLM88/Yin_U001.md#klm88-u001) on the ordinary group ring \(\mathbb Q L\).
Indeed \(L\) is torsion-free and elementary amenable, being an extension of \(K\) by a finite group.
Hence \(\mathbb Q L\) is a domain.
I checked the statement on [printed page 676](../literature/pdf/KLM88.pdf#page=2) for this use, without a new audit of its proof.

In \(\mathscr L_G\) take the span over \(F\) of representatives of \(B\).
Its dimension is \(|B|\) by clearing denominators and separating cosets.
It is a ring because conjugation preserves the field, and remains a domain.
In fact to test a product of two nonzero elements, clear the first on the left and the second on the right, using normality to write the second with right coefficients.
The resulting product is nonzero in \(\mathbb Q L\).
Right multiplication by a nonzero element in the span is now injective and left \(F\)-linear, hence surjective, so the span is a division ring.
It acts on \(Z\) by the stabilizer condition.
Taking a left basis over it shows \(|B|\mid n\).
This also applies to the individual cyclic groups, proving the order assertion.

### Finiteness of the stabilizer

We give the trace argument used for bounded-exponent linear groups.
A subgroup of \(\mathrm{GL}_m(E)\) of exponent dividing \(n\), over a characteristic-zero field \(E\), is finite.
Choose a basis \(b_i\) for the \(E\)-span of the group from within the group.
There are finitely many possible tuples \((\operatorname{Tr}(x b_i))_i\), since traces are sums of \(m\) roots of unity of order dividing \(n\).
Equal tuples for \(x,y\) imply \(\operatorname{Tr}(xy^{-1})=m\) by linearity.
All eigenvalues are then one, as seen by embedding the cyclotomic field into the complex numbers and comparing real parts.
Since \(X^n-1\) has simple roots, \(xy^{-1}=I\).

For finite rational rank, apply this first to the action of \(S\) on \(\mathbb Q\otimes_{\mathbb Z} K\).
The kernel \(S_0\) acts trivially on \(K\) by torsion-freeness.
Its lifts act \(F\)-linearly on \(Z\), giving an action of \(S_0\) on \(\operatorname{End}_F Z\) by conjugation because elements of \(K\) act by scalars.
This action is faithful.
Indeed a lift acting trivially by conjugation is scalar on \(Z\), by the matrix units.
For a nonidentity coset this is impossible since subtracting that scalar from the lift gives a nonzero element of the division ring for its cyclic group.
The trace argument now makes both \(S_0\) and \(S/S_0\) finite.

For \(n=2,4\) the exponent divides four.
Any two distinct involutions generate a finite dihedral group since their product has finite order.
The order bound makes them commute.
Thus the involutions together with the identity form an elementary abelian subgroup \(B\) of order at most \(n\), since every finite collection generates a subgroup of order at most \(n\).
It is normal, and \(S/B\) has exponent dividing two.
If \(S/B\) were infinite, finite subgroups of arbitrarily large order there would lift to finite subgroups of \(S\) of arbitrarily large order.
This proves part 2.

### An involution fixed across levels

By [C2242](Yin_C_A2242_v1.md#a-normal-subgroup-carrying-the-fixed-coefficients), \(H_j/K=\langle u_j,z_j\rangle\), \(a_j,z_j\) are distinct nonidentity involutions, and \(K\lhd H\).
The \(u_j\) are pairwise distinct since \(g_j\) is odd for \(\chi_j\), which is trivial on all later \(H_l\) and on \(K\) by [C2075](Yin_C_A2075_v1.md#the-iteration).
If \(e_j=0\) then \(u_j\) stabilizes \(W\).
This gives only finitely many indices when \(K\) has finite rational rank.
Under the same rank hypothesis the nonzero \(Y\) has finite stabilizer as well.
Hence if \(z_jY=Y\) infinitely often, some fixed nonidentity \(z\) occurs on an infinite subsequence.
In case I of C2304, \(Y\) has dimension two and \(z_jY=Y\), so the stabilizer result determines a single \(z\) on the entire indicated set even for infinite rational rank.

Whenever \(z\) occurs infinitely often, a lift lies in every \(H_i\) since \(K\le H_\infty\) and the subgroups descend.
Killing \(H_\infty\) normally in any such \(H_j\) therefore leaves a cyclic quotient generated by the image of \(u_j\), of order at most four.
But \(H_\infty\) itself has infinite index in every \(H_j\) by strict descent in C2075.
This excludes normality, also in \(H\).
For finite rational rank and normal intersection it follows that eventually \(z_j Y\ne Y\).
Then \(Y+z_jY\) has dimension at least \(t_0+1\), yielding the bounds by [C2304 (3)](Yin_C_A2304_v1.md#three-columns).

### The planes in case I

Continue in case I with the fixed \(z\).
The space \(U_j\) has dimension four and is invariant under \(u_j\).
Hence its stabilizer in \(\Gamma\) is exactly \(\langle u_j\rangle\).
For \(i<j\) the element \(u_j\) cannot be an order-four element of \(\langle u_i\rangle\) by the sign at \(i\).
Thus the \(U_j\) are distinct, and each two meet exactly in their common three-dimensional space \(W\).
Since \(a_j\) cannot stabilize the odd-dimensional \(W\), we have \(U_j=W+a_jW\) and \(\dim_F D_j=2\).
In particular the \(a_j\) are distinct.
The plane \(D_j\) is stable under \(a_j\), and \(Y\) is stable under \(z\), so these planes are pairwise distinct by the order bound for their stabilizers.
For two of the planes, \(x\) in (1) spans their intersection.
Each \(c_i\) moves that line since its stabilizer is trivial.
Thus \(x,c_i x\) span \(P_i\), proving (1).

Suppose \(a_j\) commutes with another indicated involution \(c\), stabilizing a plane \(P_2\).
With \(P_1=D_j\), (1) gives
\[
           U_j=W+a_j W=F x+F a_j x+F c x+F a_j c x .
\]
This would make \(U_j\) invariant under \(c\), since the actions on lines commute and both squares act by scalars.
Its cyclic stabilizer has just one involution \(a_j\), a contradiction.
Finally \(Y\cap a_jY\) is \(a_j\)-invariant and therefore even-dimensional.
It cannot be all of \(Y\), whose unique stabilizing involution is \(z\).
The sum \(Y+a_jY\) consequently has dimension four and equals \(U_j\).

The two coefficient orders exhaust the selected levels.
If \(H_\infty\) is normal in \(H\), an infinite set in I would still leave infinitely many in one order, which has just been excluded.
The last width conclusion now follows from C2304 and the bound \(p<k\) of [C2302](Yin_C_A2302_v1.md#statement).

## Current assessment

[Selected decision](#decision-reviewed-persistent-involution)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:30 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stabilizer bounds, the persistent involution and the exclusion at width four with normal intersection. |
| argument | [Argument](#argument) | Division over finite subgroups, the trace argument and dimension constraints from common planes. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and units for locally indicable groups. |
| dependency | [Kropholler, Linnell and Moody](../audits/literature/KLM88/Yin_U001.md#klm88-u001) | Theorem 1.4 for the ordinary rational group ring of a torsion-free abelian-by-finite group. |
| dependency | [C2304](Yin_C_A2304_v1.md#decision-reviewed-decay-exponents) | The row module, dimension constraints and the two cases at dimension three. |
| dependency | [C2302](Yin_C_A2302_v1.md#decision-reviewed-common-kernel) | Minimal kernel and the strict upper bound on its dimension. |
| dependency | [C2242](Yin_C_A2242_v1.md#decision-reviewed-common-coefficients) | Quotient generators, order, normality and common coefficients. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Sign characters and strict descent. |

### Decision reviewed-persistent-involution

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:35 |
| status | proved |
| reason | The finite subgroup order bounds and the cyclic stabilizers make case I incompatible with a normal intersection. R2274 independently checked the full argument at the stated inputs. For attribution of the self-contained linear Burnside argument I checked [Sahoo and Sury, Corollary 1.2 and Lemma 1.1, pp. 36–37](../audits/literature/SS05/readme.md#yin). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stabilizer bounds, the persistent involution and the exclusion at width four with normal intersection. |
| argument | [Argument](#argument) | Division over finite subgroups, the trace argument and dimension constraints from common planes. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and units for locally indicable groups. |
| dependency | [Kropholler, Linnell and Moody](../audits/literature/KLM88/Yin_U001.md#klm88-u001) | Theorem 1.4 for the ordinary rational group ring of a torsion-free abelian-by-finite group. |
| dependency | [C2304](Yin_C_A2304_v1.md#decision-reviewed-decay-exponents) | The row module, dimension constraints and the two cases at dimension three. |
| dependency | [C2302](Yin_C_A2302_v1.md#decision-reviewed-common-kernel) | Minimal kernel and the strict upper bound on its dimension. |
| dependency | [C2242](Yin_C_A2242_v1.md#decision-reviewed-common-coefficients) | Quotient generators, order, normality and common coefficients. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Sign characters and strict descent. |
| review | [R2274](../audits/reviews/Yin_R_A2274_v1.md#finding) | Independent inspection of the mathematical proof and its inputs at use, excluding the later attribution check. |
