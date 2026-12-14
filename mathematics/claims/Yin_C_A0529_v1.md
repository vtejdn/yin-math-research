---
author: Yin
---
# Locally finite lamps in rational corners of torsion-free groups

This project deduction was developed for Yin by the delegated researcher on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S24](../strategies/Yin_S_A0024.md#route).
It uses the [half projection of C414](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) and a first return as in [C395, (8)](Yin_C_A0395_v1.md#a-rational-unitary-from-one-projection).
The [bit operations of C491](Yin_C_A0491_v1.md#a-bit-and-its-two-directions) act up to similarity.
Here a common corner permits exact matrix units respecting adjoints for infinitely many sites at once.
The construction also controls the Fourier support of each group element, so it can be iterated.

## Statement

Assume failure of [complex strong Atiyah for torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract).
Use countable discrete groups, left convolution, the group trace \(\tau\) summed on matrix diagonals, and the [division closure](../audits/literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) \(D_{\mathbb Q}(J)\) of \(\mathbb QJ\) in \(L^0(\mathcal N(J))\), with actual affiliated inverses.

Start with any torsion-free group and apply the following operation any finite number of times.
Given \(\Gamma\) acting on a countable set \(I\), take a countable locally finite group \(H_i\) at each site, with identical groups on the same orbit, and form
\[
           W=\left(\bigoplus_{i\in I}H_i\right)\rtimes\Gamma .          \tag{1}
\]
The action moves each entry to the translated site with its value unchanged.
Orders of the finite subgroups of the lamps can be unbounded.

After \(m\) operations the resulting group \(G\) admits a surjection \(\rho:J\rightarrow G\) from a torsion-free group, a projection \(e\in D_{\mathbb Q}(J)\) of trace \(4^{-m}\), and a group representation \(g\mapsto U_g\) by unitaries of \(e\mathcal N(J)e\) such that
\[
              U_1=e,\qquad U_g\in D_{\mathbb Q}(J),\qquad
              \operatorname{supp}\widehat{U_g}\subseteq\rho^{-1}(g).
                                                                         \tag{2}
\]
Here the support refers to the group coefficients of \(U_g\delta_1\).
More precisely, for every \(j\in J\) with \(\rho(j)=g\) we have
\[
                        U_g j^{-1}\in D_{\mathbb Q}(\ker\rho).
                                                                         \tag{2a}
\]
The representation gives a normal embedding of \(\mathcal N(G)\) into this corner, preserving the trace normalized by \(\tau(e)\).
At one step, arbitrary prescribed finite matrix sizes at the sites, constant on each orbit, can be realized by commuting systems of rational matrix units in the same corner, permuted by the actor and with normalized product trace.

These assertions about the representation and the following consequences also apply on restricting to subgroups of the resulting groups.

1. For a finite integral matrix \(A\) there is a finite integral matrix \(B\) on a finitely generated torsion-free group such that
   \[
        \tau(e)\,L_-(A)\le L_-(B),\qquad
        L_-(A)=\int_{(0,1]}-\log t\,d\operatorname{Tr}\mathbf 1_{[0,t]}(|A|).
                                                                         \tag{3}
   \]
   Here \(\operatorname{Tr}\) denotes the summed group trace.
   A divergent example gives an injective positive integral Gram matrix of determinant zero on a finitely generated torsion-free group.
2. Every scalar in the rational division closure of such a group belongs to the [field \(F_{\rm tf}\) of C497](Yin_C_A0497_v1.md#statement), the union of the scalar intersections for finitely generated torsion-free groups.
   If a scalar is transcendental, the same torsion-free determinant obstruction follows.
   If individual integral determinant class holds throughout the torsion-free class, then (1) and part 2 of [C489](Yin_C_A0489_v1.md#statement) hold on all these groups.
   In particular the complex rank lattice of [A0005](../tasks/Yin_T_A0005_v1.md#contract) follows from the algebraic one on any of them with bounded torsion.
3. Suppose a family of marked groups has realizations (2), allowing restrictions of such representations, with the same positive corner trace and fixed rational formulas in finitely many group letters for the marked generators and the corner projection.
   The ambient torsion-free groups and their letters may vary.
   Under individual integral determinant class throughout the torsion-free class, \(L_-\) is uniformly bounded on the family for each fixed integral word matrix.
   For every convergent sequence in the family, ranks of every fixed complex word matrix converge to the rank at the limiting marking, even if no realization of the limit was given.
   Thus failure of either uniformity or convergence gives the same torsion-free determinant obstruction.
   This applies, for example, in one step with a varying torsion-free actor, arbitrary permutation actions and markings made of actor elements and a fixed finite list of lamp elements at designated sites of fixed types.

The results do not give a representation (2) for arbitrary groups with torsion.
They neither assert failure of strong Atiyah nor exhibit a divergent matrix.

## Argument

### A common corner and first returns

Fix a finitely generated torsion-free group \(P\) and a projection \(p\in D_{\mathbb Q}(P)\) of trace \(1/2\) by [C414, (4)](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections).
Use [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) throughout.
It preserves the trace, spectral measures and actual affiliated inverses by right coset decomposition.
In a restricted direct sum of copies of \(P\) use the copies of \(p\) as independent fair bits.
Indeed products of the bit projections and their complements on different coordinates have product trace.

Reserve two bit positions and let \(c\) be the event that the ordered pair is \(10\).
It has trace \(1/4\).
Take any countable list of lines, each assigned a prime \(l\).
On one such line put a block of \(l\) positions at each integer.
Its block at zero begins with the two reserved positions.
All other positions, including any remaining positions at zero, are fresh and disjoint between lines.
For each line use a group letter \(S\) permuting copies of \(P\) by the shift along this line, fixing the positions outside it.
Choose the direction so that \(S^{-j}xS^j\) reads at block \(j\) what \(x\) reads at zero.
Shifts on different lines need not commute.
They can be taken as generators of a free group.

For the chosen line let \(E\) be the event that the block at zero is nonconstant.
We have \(c\le E\).
The rotations on the nonconstant binary words of length \(l\) have orbits of size \(l\) since \(l\) is prime.
Choose one word per orbit, say the lexicographically least, and let \(b_a\) be the event of the \(a\)-th rotation of these representatives, \(a\in\mathbb Z/l\mathbb Z\).
Fix the direction by letting the coordinate permutation send \(b_a\) to \(b_{a+1}\) by conjugation.
The \(b_a\) partition \(E\) and have trace \(\tau(E)/l\).

Put
\[
       D=1-(1-E)S,\qquad V=E S D^{-1} E,\qquad
       q_a=c V^* b_a V c .                                         \tag{4}
\]
For \(D\xi=0\) the norm equality gives \(ES\xi=0\), hence \(\xi=S\xi\).
The letter \(S\) has infinite order, so \(\xi=0\).
The polar decomposition and finiteness of the trace give dense range and an actual affiliated inverse.
Write \(E_j=S^{-j}ES^j\) and
\[
                 f_n=E\prod_{0<j<n}(1-E_j)E_n,\qquad n\ge1.
\]
These orthogonal projections sum to \(E\) by independence and \(\tau(E)>0\).
Multiplication by \(D\) shows
\[
     D^{-1}f_n=\sum_{j=0}^{n-1} S^j f_n,\qquad V f_n=S^n f_n.
\]
The ranges \(S^n f_n S^{-n}\) select a preceding visit at distance \(n\) and no intervening visit.
They are disjoint subprojections of \(E\) and their traces sum to \(\tau(E)\).
Thus the strong sum of the partial isometries \(S^n f_n\) is unitary on \(E\) and agrees with \(V\), since their difference vanishes on all \(f_n\) and \(1-E\).
This also proves boundedness of the affiliated expression in (4).

The range projections commute with the block events, so the off-diagonal terms in \(V^*b_aV\) vanish and
\[
       q_a=c\sum_{n\ge1}\left(\prod_{0<j<n}(1-E_j)\right)S^{-n} b_a S^n .
                                                                         \tag{5}
\]
In particular \(q_a\) lies in the von Neumann algebra of the bit positions alone and belongs to the rational division closure by (4).
Inside \(c\) it records the orientation at the next nonconstant block.
These orientations are independent between lines under the normalized trace on \(c\), each uniform on its \(l\) values.
Indeed (5) uses only the common factor \(c\) and the strictly positive blocks of the given line.
Their geometric waiting probabilities give \(\sum_{n\ge1}(1-\tau(E))^{n-1}\tau(E)/l=1/l\).
A group letter rotating every nonzero block of this line by \(a\), fixing the origin, sends \(q_0\) to \(q_a\) by conjugation.
This last property will allow different group letters with the same action on the bits.

### Matrix units and the degrees of the lamps

At site \(i\) choose a chain
\[
                    \{1\}=H_{i,0}\le H_{i,1}\le\cdots
                            \quad\text{with union }H_i
\]
of finite groups by adjoining the elements of a countable enumeration.
Use the same choices throughout each orbit.
At step \(n\) choose representatives \(r\) of the right cosets \(H_{i,n-1}r\) in \(H_{i,n}\), including \(1\).
Factor their number into primes and give the site a fresh line per prime factor, with repetition.
Assign the representatives bijectively to the digit vectors in the product of those cyclic sets, assigning \(1\) to zero.
An index one uses the empty vector.
The products of the corresponding \(q_a\)'s over the new lines form a partition \((Q_{i,n,r})_r\) of \(c\), with empty product \(c\) in this corner.

For \(r\ne1\) introduce a free generator \(t_{i,n,r}\) acting by the vector of rotations on the nonzero blocks of those lines and fixing all remaining positions.
Write \(t_{i,n,1}=1\).
The group \(F_i\) on these free generators uses all levels at site \(i\).
Take as acting group on the bit positions
\[
           L=\left(\bigoplus_i F_i\right)*F_{\rm shifts},
           \qquad K=\left(\bigoplus_{\rm positions}P\right)\rtimes L ,
\]
where the second free factor is free on the shifts in (4).
The prescribed actions respect the commutations between different \(F_i\)'s by disjointness.
The groups \(L,K\) are torsion-free by reduced words for free products, coordinatewise torsion-freeness and projection to the quotient of a semidirect product.
There is an epimorphism
\[
                 \sigma:K\longrightarrow\bigoplus_i H_i
\]
killing the copies of \(P\) and the shifts and sending \(t_{i,n,r}\) to \(r\) at site \(i\).
It is a homomorphism because the different site images commute, and it is onto by successive right coset decompositions.

Fix a site and suppress \(i\).
Start with \(T_{0,1}=1,\ P_0=c\).
For \(a\in H_{n-1}\) put
\[
         T_{n,a r}=T_{n-1,a}t_{n,r},\qquad P_n=P_{n-1}Q_{n,1},
         \qquad E^{(n)}_{x,y}=T_{n,x}P_n T_{n,y}^{-1}
                                      \quad(x,y\in H_n).            \tag{6}
\]
All \(T_{n,x}\) fix \(c\) by conjugation, and \(\sigma(T_{n,x})=x\) at this site.
By (5) each new actor fixes the old orientation projections and the old actors fix the new ones.
Thus the diagonal elements in (6) are the products of the projections for their successive digits.
They partition \(c\) into equal nonzero traces.
The partial isometries \(T_{n,x}P_n\) have common initial projection \(P_n\) and these orthogonal ranges.
Consequently (6) gives matrix units respecting adjoints, and
\[
         \sum_r E^{(n)}_{a r,b r}
               =T_{n-1,a}\left(\sum_r P_{n-1}Q_{n,r}\right)T_{n-1,b}^{-1}
               =E^{(n-1)}_{a,b}.                                  \tag{7}
\]
This needs no commutation of the old actors with the new actors.
Since \(P_n\) is supported on the bit subgroup, the Fourier support of \(E^{(n)}_{x,y}\) lies over \(xy^{-1}\) under \(\sigma\).

At distinct sites the matrix units commute by (5) and the commuting actor groups.
Choose finitely many distinct sites and one level at each.
The products of their matrix units are matrix units with sum of diagonal elements \(c\), hence with normalized product trace.
To realize arbitrary additional finite matrix sizes, use an extra copy of the site set, with a cyclic group of the desired order at each copied site.
In that case compose \(\sigma\) with the projection forgetting those additional lamp values.
This preserves equivariance and all asserted support properties on the original sites.
For the given \(H_i\) use the permutation matrices
\[
                V_i(h)=\sum_{y\in H_{i,n}} E^{(n)}_{h y,y}
                                   \quad(h\in H_{i,n}).
\]
Equation (7) makes these unitaries in the corner independent of further enlargement.
They represent \(H_i\) and have Fourier support over \(h\) at that site.
Their products \(V(f)\) for finitely supported configurations \(f\) represent the entire direct sum with unit \(c\) and support in \(\sigma^{-1}(f)\).
Indeed an operator supported over \(f\) maps the subspace over \(g\) into that over \(fg\), by right translations of its vector at the identity and boundedness.
This proves the support assertion for products without requiring absolute summability.

In fact for every \(k\in K\) with \(\sigma(k)=f\),
\[
                 V(f) k^{-1}\in D_{\mathbb Q}(\ker\sigma).            \tag{8}
\]
All shifts and bit positions lie in \(\ker\sigma\), so (4) gives \(P_n\) in this division closure.
Conjugation by any element of \(K\) preserves the closure by normality and preservation of actual inverses.
The identity
\[
       E^{(n)}_{x,y}=(T_{n,x}P_nT_{n,x}^{-1})(T_{n,x}T_{n,y}^{-1})
\]
therefore gives (8) for each term with its indicated degree.
Two group lifts differ by an element of the kernel.
This allows the same lift in every summand, and multiplication preserves the assertion by the same normality.

### Permutation actions and iteration

The action of \(\Gamma\) on the sites induces an action on \(K\) by relabeling the corresponding lines, shifts, free generators and bit positions, fixing the two reserved positions.
This respects the action of \(L\) on the bits, makes \(\sigma\) equivariant and sends every system (6) to the same system at the new site.
All its equalities are compatible with (4) since the automorphisms preserve the actual inverses.

Suppose that \(\Gamma\) has data (2) and (2a), denoted by \(\rho_0:J_0\rightarrow\Gamma\), \(e_0\) and \(U_\gamma^0\).
At the initial step take the identity quotient, the identity projection and the group letters themselves.
For (1) take
\[
           J=K\rtimes_{\rho_0} J_0,\qquad
           \rho(k,j)=(\sigma(k),\rho_0(j)).
\]
The action factors through \(\Gamma\).
Equivariance gives a surjective homomorphism, and \(J\) is torsion-free since \(J_0\) and \(K\) are.
The subgroup \(\ker\rho_0\) commutes with \(K\).
Hence \(e_0\in D_{\mathbb Q}(\ker\rho_0)\) commutes with \(\mathcal N(K)\), and \(c\) commutes with \(\mathcal N(J_0)\).
The projection \(e=ce_0\) has trace \(\tau(e_0)/4\) by the product trace on \(K\times\ker\rho_0\).

Put
\[
                         U_{(f,\gamma)}= V(f) U_\gamma^0.
\]
For \(j\) over \(\gamma\), write \(U_\gamma^0=d j\) as in (2a).
The coefficient \(d\) is bounded, belongs to \(\mathcal N(\ker\rho_0)\) and commutes with \(\mathcal N(K)\).
Thus \(U_\gamma^0 V(f)=V(\gamma f)U_\gamma^0\).
The same calculation applies to every matrix unit.
This proves the representation law, with unit \(e\) and adjoints representing inverses, and gives covariance for the matrix units multiplied by \(e_0\).
Their trace on the new corner is unchanged after normalization.
For \(k\) over \(f\) we have
\[
                  U_{(f,\gamma)} (k j)^{-1}
                    =V(f) d k^{-1}=(V(f) k^{-1}) d .
\]
Both factors on the right are over \(D_{\mathbb Q}(\ker\rho)\) by (8), (2a) for the actor, and subgroup inclusion.
This proves (2a) and hence (2) at the next step.

### The regular representation and the two transfers

For data (2) let \(\mathcal H_g=e\ell^2(\rho^{-1}(g))\).
Since \(e\) is supported on the kernel, these are orthogonal with sum \(e\ell^2(J)\).
The unitary \(U_g\) of the corner takes \(\mathcal H_1\) onto \(\mathcal H_g\) by the support inclusions for \(U_g\) and \(U_{g^{-1}}\).
Thus \(\delta_g\otimes\xi\mapsto U_g\xi\) identifies the representation with copies of the left regular representation, on the Hilbert space tensor product of \(\ell^2(G)\) and \(\mathcal H_1\).
It yields the claimed normal embedding.
The vector \(e\delta_1\in\mathcal H_1\) has squared norm \(\tau(e)\), giving the trace factor.
Restriction to a subgroup \(H\le G\) again gives copies of its regular representation on right cosets with the same trace factor.
One can even use \(\rho^{-1}(H)\) as the ambient torsion-free group, since each \(U_h\) is a product of an element of \(D_{\mathbb Q}(\ker\rho)\) and a lift of \(h\) by (2a).
For fixed formulas on a family of subgroups we allow the original ambient groups.

For a finite matrix \(A\) write \(\widetilde A\) for its image, acting by zero off the corner.
All positive singular measures and ranks are multiplied by \(\tau(e)\).
For integral \(A\), the entries of \(\widetilde A\) lie in \(D_{\mathbb Q}(J)\), hence in the rational regular closure.
All the expressions use only finitely many group letters.
Pass to their finitely generated subgroup, where the actual inverses still exist by the right coset decomposition.
Apply [C516, (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) to \(\widetilde A\) to obtain (3).
Padding with zeros preserves positive singular measures.
The [injective Gram reduction of C461](Yin_C_A0461_v1.md#statement) yields the stated divergence implication.

If \(\lambda\) is a scalar given by a rational expression over a subgroup, its image \(\lambda e\) belongs to \(D_{\mathbb Q}(J)\).
Indeed the copies of the regular representation preserve affiliated operations, and each required corner inverse of \(a\) is realized by \((a+1-e)^{-1}e\).
The zero-rank locus of \(\lambda e-z e\) in \(z\) is exactly \(\{\lambda\}\).
Use rational formulas for both fixed coefficients and the [Schur realization of C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations).
There are no inversions depending on \(z\), so this is a rank sublevel of a polynomial matrix over a torsion-free rational group ring, with bound the size of the pivot.
By [C497, (2)](Yin_C_A0497_v1.md#statement) the singleton is defined over \(F_{\rm tf}\).
The monic greatest common divisor of its defining polynomials over this field is \((z-\lambda)^a\) for some \(a\ge1\), since it has precisely that root over \(\mathbb C\).
Its next coefficient gives \(\lambda\in F_{\rm tf}\).
The transcendental consequence follows by part 3 of C497 and the standing failure hypothesis.

Assume now individual integral determinant class for all torsion-free groups.
Apply [C491, part 3](Yin_C_A0491_v1.md#statement) to the Schur realization of the image of any polynomial matrix over \(\overline{\mathbb Q}G\), also for subgroups.
The variables enter only in the output, and passing to this realization multiplies the original rank by \(\tau(e)>0\) and adds the constant pivot size.
Thus maximality on the variety of algebraic relations and the supremum over algebraic points in (1) of C489 both transfer.
In particular the one-parameter hypothesis of C489 holds.
The same representation on direct powers uses the direct product of the torsion-free groups, product projection and tensor products of the group unitaries, still satisfying (2).
This gives part 2 of C489 by its hypotheses on powers.
Limits of ranks in a fixed closed lattice belong to that lattice, giving the stated bounded-torsion implication.

### Fixed formulas and marked convergence

Pad a fixed integral word matrix with zeros to make it square if necessary.
The Schur realization above then uses a fixed rational word matrix by the hypothesis on formulas.
Clearing a fixed denominator gives one integral template.
By [C448, (5)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) the positive singular mass of the image up to \(u\) is bounded by that of this template up to \(a u\), with \(a\ge1\) the denominator.
Indeed the image is bounded and the auxiliary pivot has an actual affiliated inverse.
By [C448, (7)](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) the negative logarithmic integral of the template is uniformly bounded under the two hypotheses.
Integration up to \(1/a\) and the trivial bound by the column count above \(1/a\) give the asserted uniform bound after division by the fixed positive trace.

For the complex rank assertion, pass along any subsequence to one on which the torsion-free markings used by the formulas converge.
Use just the subgroup generated by their finite list of letters and diagonal selection of truth values of all word equalities.
The limiting group is torsion-free since every implication \(w^n=1\Rightarrow w=1\) for \(n>0\) passes to the limit.
By C491, ranks of all fixed complex word matrices converge along this subsequence.
The rational formulas remain defined at the limit.
Indeed induct on the inverse gates, using the Schur realization for each operand.
Full rank of each square operand persists by convergence of the bordered rank and the fixed pivot size.
The same argument now gives convergence of ranks of every fixed matrix expression in these formulas.
Adjoints can be pushed inside the formulas before doing this.
All projection and corner unitarity identities persist by taking rank zero for the differences.
In particular the resulting affiliated operators are bounded, since the square of the absolute value of each generator is the limiting corner projection.
The trace of the limiting projection equals the prescribed trace by rank convergence.

We justify convergence of traces of the resulting words in the corner unitaries.
Fix one word and denote its value, including at the limiting marking of the torsion-free groups, by \(X\).
Take the fixed linear equations for its graph as in [C516, (3)–(4)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
For their matrix \(D\) and the selection \(R\) of the input and output coordinates, put
\[
             P=\pi_{\ker D},\qquad C=R P R^*,\qquad Q=s(C).
\]
Here \(Q\) is the graph projection of \(X\), of summed trace one since the input has one coordinate in the full ambient algebra.

The matrices \(D\) have uniformly bounded norm and converge in trace moments with the coordinate matrices by marked convergence.
The same moment convergence holds with \(P\).
Indeed approximate \(\mathbf1_{\{0\}}\) on the spectrum of \(D^*D\) by continuous cutoffs equal to one at zero, between zero and one and supported near zero.
For each fixed cutoff, polynomial approximation gives moment convergence.
The trace norm error against \(P\) is the trace of the cutoff minus the nullity, so its upper limit tends to zero with the cutoff width by nullity convergence.
Replacing one factor at a time in each product controls the moment error by these trace norms times uniform norm bounds.
Now \(C\) converges in moments and its kernel has constant trace one, including at the limit.
The same cutoff argument applied to \(C\) gives moment convergence for \(Q\) with the coordinate matrices.
The lower left block of the graph projection is
\[
                       X(1+X^*X)^{-1}=X/2
\]
since \(X^*X\) is the corner projection.
This proves trace convergence for the word.

By (2) the normalized trace of each such word along the sequence equals the indicator of its being trivial in the original marking.
Consequently the limiting corner unitaries have all the regular trace moments of the original limiting group.
For each complex word matrix their positive singular measures therefore agree with those on this group up to the corner trace, by polynomial approximation on a common bounded interval for the squared singular values.
This identifies the limiting rank of the rational formula with the required scaled rank.
Since every subsequence has such a further subsequence, the unscaled ranks converge on the original sequence.

In the one-step example of the statement take the same half projection and the same finite stages containing the designated lamp elements at each of their fixed types.
Formulas (4) and (6) then use a fixed finite list of operations and marked group letters, regardless of site coincidences or the permutation action.
Actor elements use ordinary group letters multiplied by \(c\).
The general transfer of divergence follows again from C461.
No uniform cost for arbitrary growing lamp data is asserted.

A bounded search on 14 December 2026 UTC using full groups, Bernoulli shifts, lamplighter regular closures, wreath products, torsion-free groups and the Atiyah and determinant conjectures gave no external input for the common corner or its iteration.
The search was stopped once the first-return and rank arguments above sufficed.

## Current assessment

[Selected decision](#decision-reviewed-lamp-corner)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T00:51 |
| status | open |
| reason | The common corner, support over the quotient, iteration, determinant and coefficient transfers and the limiting trace argument await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(3), the matrix units, the iterated representations and all three consequences under the stated hypotheses. |
| argument | [Argument](#argument) | First returns, prime factors, compatible matrix units, support and covariance, regular representations, rational systems and graph projections in marked limits. |
| dependency | [C414](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) | The actual half projection on a finitely generated torsion-free group under failure of complex strong Atiyah. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, traces and affiliated inverses, also over the rationals. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Lower logarithmic tail for a matrix over the rational regular closure and support of the compressed kernel as the graph projection. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Injective integral Gram reduction in the torsion-free class. |
| dependency | [C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Fixed actual Schur realizations and rank difference with the pivot. |
| dependency | [C497](Yin_C_A0497_v1.md#decision-reviewed-scalar-recovery) | The field defining torsion-free rank sublevels and its transcendental obstruction. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Complex coefficients and marked rank convergence throughout the torsion-free class under both hypotheses. |
| dependency | [C489](Yin_C_A0489_v1.md#decision-reviewed-complex-induction) | The power criterion and consequences of one-parameter maximality. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The bounded Schur complement inequality and uniformity for a fixed integral template. |

### Decision reviewed-lamp-corner

| Field | Value |
| --- | --- |
| date | 2026-12-14T01:08 |
| status | proved |
| reason | Under failure of complex strong Atiyah the first return produces independent orientations on one fixed corner. The compatible matrix units have kernel coefficients after removal of a lift. This gives the representations, iterations and transfers, with the additional determinant hypothesis where stated. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(3), the matrix units, the iterated representations and all three consequences under the stated hypotheses. |
| argument | [Argument](#argument) | First returns, prime factors, compatible matrix units, support and covariance, regular representations, rational systems and graph projections in marked limits. |
| dependency | [C414](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) | The actual half projection on a finitely generated torsion-free group under failure of complex strong Atiyah. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, traces and affiliated inverses, also over the rationals. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Lower logarithmic tail for a matrix over the rational regular closure and support of the compressed kernel as the graph projection. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Injective integral Gram reduction in the torsion-free class. |
| dependency | [C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Fixed actual Schur realizations and rank difference with the pivot. |
| dependency | [C497](Yin_C_A0497_v1.md#decision-reviewed-scalar-recovery) | The field defining torsion-free rank sublevels and its transcendental obstruction. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Complex coefficients and marked rank convergence throughout the torsion-free class under both hypotheses. |
| dependency | [C489](Yin_C_A0489_v1.md#decision-reviewed-complex-induction) | The power criterion and consequences of one-parameter maximality. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The bounded Schur complement inequality and uniformity for a fixed integral template. |
| review | [Independent finding R472](../audits/reviews/Yin_R_A0472_v1.md#finding) | All assertions, including (2a), the first return with an affiliated inverse, group and trace identifications, and the two convergence arguments. |
